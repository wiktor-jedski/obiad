#!/usr/bin/env bash
# Each action starts from factory settings. No arguments builds all recipe views.
set -euo pipefail
cd "$(dirname "$0")"
exec blender -b --factory-startup --python-exit-code 1 -P model.py -- --encode "$@"
