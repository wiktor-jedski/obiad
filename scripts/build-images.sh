#!/usr/bin/env bash
set -euo pipefail

if [[ ! -s .release/release.json ]]; then
    echo 'Prepare .release before building images.' >&2
    exit 1
fi

for target in backend setup frontend; do
    echo "Building obiad-$target"
    if ! docker build --load --platform linux/amd64 --target "$target" -t "obiad-$target:local" . >/dev/null 2>&1; then
        echo "Could not build obiad-$target." >&2
        exit 1
    fi
done
