#!/usr/bin/env bash
set -euo pipefail

if [[ ! -s .release/release.json ]]; then
    echo 'Prepare .release before building images.' >&2
    exit 1
fi

echo "Building backend, setup and frontend images"
if ! docker buildx bake --file docker-bake.hcl --load >/dev/null 2>&1; then
    echo "Could not build release images." >&2
    exit 1
fi
