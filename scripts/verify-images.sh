#!/usr/bin/env bash
set -euo pipefail

# Only stage names may reach CI logs. Build metadata and responses are private.
exec 3>&2 >/dev/null 2>&1
stage() {
    current=$1
    echo "$current" >&3
}

stage 'Preparing an isolated verification project'
project="obiad-verify-$(cat /proc/sys/kernel/random/uuid)"
compose=(docker compose --env-file /dev/null -p "$project" -f scripts/verify-images.yml)
cleanup() {
    local status=$?
    if (( status != 0 )); then
        echo "Failed: $current" >&3
    fi
    if ! "${compose[@]}" down --volumes --remove-orphans --timeout 5; then
        echo 'Could not remove the verification project.' >&3
        exit 1
    fi
    exit "$status"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

photo_layer() {
    local layers
    layers=$(docker image inspect --format '{{json .RootFS.Layers}}' "$1")
    # History lists the newest layer first and includes metadata-only steps.
    docker image history --no-trunc --format '{{json .}}' "$1" |
        jq -ser --argjson layers "$layers" '
            map(select(.Size != "0B")) | to_entries |
            map(select(.value.CreatedBy | startswith("COPY ") and contains("/opt/obiad/release/images"))) |
            select(length == 1) | $layers[-1 - .[0].key]'
}

request() {
    "${compose[@]}" exec -T "$1" wget -Y off -S -T 5 -O "${3:--}" "http://127.0.0.1:8080/$2"
}

check_digest() {
    local digest
    digest=$(sha256sum)
    [[ ${digest%% *} == "$1" ]]
}

stage 'Checking the packaged release offline'
manifest=.release/release.json
"${compose[@]}" run --rm -T check
"${compose[@]}" run --rm -T --entrypoint cat check /opt/obiad/release/release.json | cmp - "$manifest"

stage 'Checking that setup and frontend share the photo layer'
setup_layer=$(photo_layer obiad-setup:local)
frontend_layer=$(photo_layer obiad-frontend:local)
[[ $setup_layer == "$frontend_layer" ]]

stage 'Starting a fresh PostgreSQL instance'
"${compose[@]}" up --wait --wait-timeout 60 postgres
stage 'Applying setup and loading the catalog'
"${compose[@]}" run --rm -T setup
stage 'Checking backend and frontend health'
"${compose[@]}" up --wait --wait-timeout 60 backend frontend
request backend api/v1/food-objects/random |
    jq -e --slurpfile release "$manifest" '.foodObjectId as $id | $release[0].mealIds | index($id) != null'

stage 'Checking the served manifest and recipe'
request frontend release.json | cmp - "$manifest"
index=.release/recipe-assets/index.json
check_digest "$(jq -er .recipeIndexSha256 "$manifest")" < "$index"
recipe=$(jq -er '.[0][2] | select(test("^[0-9]+-[a-f0-9]{64}\\.json$"))' "$index")
checksum=${recipe#*-}
request frontend "recipes/$recipe" | check_digest "${checksum%.json}"

stage 'Checking the served photo'
photo=$(jq -er 'first(.images[]).file' "$manifest")
request frontend "$photo" | check_digest "$(jq -er 'first(.images[]).sha256' "$manifest")"

stage 'Checking that the catalog returns HTTP 404'
if response=$(request frontend catalog.json /dev/null 2>&1); then
    exit 1
fi
[[ ${response#*HTTP/1.1 } == '404 '* ]]
