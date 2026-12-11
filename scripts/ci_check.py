#!/usr/bin/env python3
"""Run repository CI checks."""

from __future__ import annotations

import argparse
import os
import secrets
import shlex
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parents[1]
BACKEND_ROOT = REPO_ROOT / "backend"
FRONTEND_ROOT = REPO_ROOT / "frontend"
POSTGRES_IMAGE = "postgres:17-alpine"
POSTGRES_CONTAINER_PORT = "5432/tcp"
POSTGRES_START_TIMEOUT_SECONDS = 60


def run_checked(
    command: list[str],
    *,
    cwd: Path = REPO_ROOT,
    env: dict[str, str] | None = None,
    capture_output: bool = False,
) -> subprocess.CompletedProcess[str]:
    """Run command, echoing it without printing environment-provided credentials."""

    print(f"+ {shlex.join(command)}", flush=True)
    return subprocess.run(
        command,
        cwd=cwd,
        env=env,
        check=True,
        text=True,
        capture_output=capture_output,
    )


def run_no_output_check(command: list[str], *, cwd: Path, failure: str) -> None:
    """Run a command and fail when it reports matching files."""

    result = run_checked(command, cwd=cwd, capture_output=True)
    if result.stdout.strip():
        print(result.stdout, file=sys.stderr, end="")
        raise RuntimeError(failure)


def container_is_running(container_name: str) -> bool:
    """Return whether Docker reports the disposable container as running."""

    result = subprocess.run(
        ["docker", "inspect", "--format={{.State.Running}}", container_name],
        cwd=REPO_ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0 and result.stdout.strip() == "true"


def wait_for_postgres(container_name: str) -> None:
    """Wait until PostgreSQL accepts connections or fail with container logs."""

    deadline = time.monotonic() + POSTGRES_START_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        readiness = subprocess.run(
            [
                "docker",
                "exec",
                container_name,
                "pg_isready",
                "--host=127.0.0.1",
                "--username=postgres",
                "--dbname=postgres",
            ],
            cwd=REPO_ROOT,
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if readiness.returncode == 0:
            print("PostgreSQL is ready.", flush=True)
            return
        if not container_is_running(container_name):
            break
        time.sleep(0.25)

    subprocess.run(
        ["docker", "logs", container_name],
        cwd=REPO_ROOT,
        check=False,
    )
    raise RuntimeError("PostgreSQL did not become ready")


def published_postgres_port(container_name: str) -> int:
    """Return Docker's randomly assigned loopback port for PostgreSQL."""

    result = run_checked(
        ["docker", "port", container_name, POSTGRES_CONTAINER_PORT],
        capture_output=True,
    )
    endpoints = result.stdout.strip().splitlines()
    if len(endpoints) != 1:
        raise RuntimeError(
            f"expected one PostgreSQL port mapping, got {result.stdout.strip()!r}"
        )
    host, separator, port = endpoints[0].rpartition(":")
    if separator != ":" or host != "127.0.0.1" or not port.isdecimal():
        raise RuntimeError(f"unexpected PostgreSQL port mapping: {endpoints[0]!r}")
    return int(port)


def run_frontend_checks() -> None:
    """Install frontend dependencies and run frontend checks and tests."""

    run_checked([sys.executable, "scripts/test_release_animations.py"])
    run_checked(
        [
            "uv",
            "run",
            "python",
            "scripts/check_comments.py",
            "frontend",
            "--extension",
            ".ts",
            "--max-comment-lines",
            "2",
        ]
    )
    run_checked(
        [
            "uv",
            "run",
            "python",
            "scripts/check_comments.py",
            "frontend",
            "--extension",
            ".svelte",
            "--max-comment-lines",
            "2",
        ]
    )
    run_checked(["bun", "install", "--frozen-lockfile"], cwd=FRONTEND_ROOT)
    run_checked(["bun", "run", "generate:api"], cwd=FRONTEND_ROOT)
    run_checked(["bun", "run", "typecheck"], cwd=FRONTEND_ROOT)
    run_checked(["bun", "run", "format:check"], cwd=FRONTEND_ROOT)
    run_checked(["bun", "run", "lint"], cwd=FRONTEND_ROOT)
    run_checked(["bun", "test"], cwd=FRONTEND_ROOT)
    run_checked(
        ["bun", "test", "./tools/animation-review/recipes.test.ts"],
        cwd=FRONTEND_ROOT,
    )


def run_backend_checks() -> None:
    """Generate backend code and run all backend tests."""

    run_checked(
        [
            "uv",
            "run",
            "python",
            "scripts/check_comments.py",
            "backend",
            "--extension",
            ".go",
            "--max-comment-lines",
            "2",
        ]
    )
    run_checked(["go", "generate", "./..."], cwd=BACKEND_ROOT)
    run_no_output_check(
        ["go", "tool", "goimports", "-l", "."],
        cwd=BACKEND_ROOT,
        failure="goimports found files that need formatting",
    )
    run_no_output_check(
        ["go", "tool", "gofumpt", "-l", "."],
        cwd=BACKEND_ROOT,
        failure="gofumpt found files that need formatting",
    )
    run_checked(["go", "tool", "golangci-lint", "run", "./..."], cwd=BACKEND_ROOT)

    container_name = f"obiad-ci-postgres-{os.getpid()}-{secrets.token_hex(4)}"
    password = secrets.token_urlsafe(24)
    docker_env = os.environ.copy()
    docker_env["POSTGRES_PASSWORD"] = password

    try:
        run_checked(
            [
                "docker",
                "run",
                "--detach",
                "--rm",
                "--name",
                container_name,
                "--env",
                "POSTGRES_PASSWORD",
                "--publish",
                "127.0.0.1::5432",
                POSTGRES_IMAGE,
            ],
            env=docker_env,
            capture_output=True,
        )
        wait_for_postgres(container_name)
        port = published_postgres_port(container_name)
        database_url = (
            f"postgres://postgres:{quote(password, safe='')}"
            f"@127.0.0.1:{port}/postgres?sslmode=disable"
        )
        test_env = os.environ.copy()
        test_env.pop("OBIAD_TEST_PHASE27", None)
        test_env["OBIAD_TEST_ADMIN_DATABASE_URL"] = database_url
        run_checked(
            ["go", "test", "-v", "-count=1", "./..."],
            cwd=BACKEND_ROOT,
            env=test_env,
        )
    finally:
        print("Stopping disposable PostgreSQL.", flush=True)
        subprocess.run(
            ["docker", "rm", "--force", container_name],
            cwd=REPO_ROOT,
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def run_e2e_checks() -> None:
    """Install frontend dependencies and run the real-stack E2E suite."""

    run_checked(["bun", "install", "--frozen-lockfile"], cwd=FRONTEND_ROOT)
    run_checked(["bun", "run", "test:e2e"], cwd=FRONTEND_ROOT)


def run_ci_checks(
    *, backend: bool = False, frontend: bool = False, e2e: bool = False
) -> None:
    """Run the data-boundary check and selected CI checks."""

    run_checked(
        [sys.executable, "scripts/check_data_boundary.py", "--application-only"]
    )

    if not any((backend, frontend, e2e)):
        backend = frontend = e2e = True
    if frontend:
        run_frontend_checks()
    if backend:
        run_backend_checks()
    if e2e:
        run_e2e_checks()


def main() -> int:
    """Run CI checks and return a shell-compatible status code."""

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--backend", action="store_true", help="run backend generation and tests"
    )
    parser.add_argument(
        "--frontend", action="store_true", help="run frontend checks and tests"
    )
    parser.add_argument(
        "--e2e", action="store_true", help="run the real-stack Playwright suite"
    )
    args = parser.parse_args()

    try:
        run_ci_checks(backend=args.backend, frontend=args.frontend, e2e=args.e2e)
    except FileNotFoundError as error:
        print(f"error: required command not found: {error.filename}", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as error:
        if error.stdout:
            print(error.stdout, file=sys.stderr, end="")
        if error.stderr:
            print(error.stderr, file=sys.stderr, end="")
        return error.returncode or 1
    except RuntimeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
