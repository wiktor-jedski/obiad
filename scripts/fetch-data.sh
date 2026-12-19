#!/usr/bin/env bash
set +x
set -euo pipefail
umask 077

: "${DEPLOY_KEY:?missing release deploy key}"
keys=$(mktemp -d /tmp/obiad-key.XXXXXXXXXX)
trap 'rm -rf -- "$keys"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
printf '%s\n' "$DEPLOY_KEY" > "$keys/key"
unset DEPLOY_KEY

echo 'github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl' > "$keys/known_hosts"
export GIT_SSH_COMMAND="ssh -F /dev/null -i $keys/key -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o GlobalKnownHostsFile=/dev/null -o UserKnownHostsFile=$keys/known_hosts"
if ! git -c submodule.data.url=git@github.com:wiktor-jedski/obiad-data.git \
    submodule update --init --checkout --depth 1 -- data >/dev/null 2>&1; then
    echo 'Could not fetch the pinned release data.' >&2
    exit 1
fi
