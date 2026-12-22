#!/usr/bin/env bash
set -euo pipefail

cache_tag=buildcache
export -n REGISTRY_TOKEN
DOCKER_CONFIG=$(mktemp -d)
export DOCKER_CONFIG
trap 'rm -rf "$DOCKER_CONFIG"' EXIT
docker login ghcr.io -u "$REGISTRY_USER" --password-stdin <<< "$REGISTRY_TOKEN"

case "$1" in
    build)
        RELEASE_CACHE_TAG=$cache_tag bash scripts/build-images.sh
        ;;
    refresh)
        # Reuse the published manifest without creating a new image index.
        read -ra refs <<< "${RELEASE_REFS:?}"
        for ref in "${refs[@]}"; do
            docker buildx imagetools create --prefer-index=false --tag "${ref%@*}:$cache_tag" "$ref"
        done
        ;;
    *)
        echo 'Usage: release-cache.sh build|refresh' >&2
        exit 2
        ;;
esac
