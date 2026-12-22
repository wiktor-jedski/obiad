"""Wait for the checks in the current workflow run before publishing local images."""

import json
import os
import subprocess
import time

REQUIRED = {
    "Backend checks",
    "Frontend static checks",
    "Playwright (1/2)",
    "Playwright (2/2)",
    "Playwright (serial)",
    "Search performance checks",
}


def pending_checks(jobs: list[dict]) -> set[str]:
    """Reject non-successful conclusions, including skipped and cancelled checks."""
    checks = [job for job in jobs if job["name"] in REQUIRED]
    if len({job["name"] for job in checks}) != len(checks):
        raise SystemExit("Release blocked by duplicate check names")
    pending = REQUIRED.copy()
    for job in checks:
        if job["status"] != "completed":
            continue
        name = job["name"]
        if job["conclusion"] != "success":
            raise SystemExit(f"Release blocked by {name}: {job['conclusion']}")
        pending.remove(name)
    return pending


def main() -> None:
    """Query only this run. The workflow step limits the total wait time."""
    repository = os.environ["GITHUB_REPOSITORY"]
    run = os.environ["GITHUB_RUN_ID"]
    endpoint = f"repos/{repository}/actions/runs/{run}/jobs?filter=latest&per_page=100"
    while True:
        result = subprocess.check_output(["gh", "api", endpoint], text=True)
        pending = pending_checks(json.loads(result)["jobs"])
        if not pending:
            print("All required checks passed.")
            return
        print("Waiting for:", ", ".join(sorted(pending)), flush=True)
        time.sleep(5)


if __name__ == "__main__":
    main()
