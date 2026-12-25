#!/usr/bin/env bash
set -euo pipefail
image=${1:?usage: scripts/docker-smoke.sh IMAGE}
uid=$(docker run --rm --network none --entrypoint id "$image" -u)
test "$uid" = 10001
echo "Verified uid $uid"
docker run --rm --network none "$image" --version | grep -F '2.0.0'
docker run --rm --network none "$image" witness --eip 4844 --list | grep -F EIP4844-GAS-PER-BLOB
# Use the same verified inputs as the CLI and permit Git to read just those mounts.
root=$(cd "$(dirname "$0")/.." && pwd)
dir=$(mktemp -d)
trap 'rm -rf -- "$dir"' EXIT
umask 022
cd "$dir"
chmod 755 .
source "$root/scripts/demo-inputs.sh"
docker run --rm --network none -v "$dir:/data:ro" \
  -e GIT_OPTIONAL_LOCKS=0 -e GIT_CONFIG_COUNT=2 \
  -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0=/data/besu \
  -e GIT_CONFIG_KEY_1=safe.directory -e GIT_CONFIG_VALUE_1=/data/EIPs \
  "$image" --no-cloud witness --eip 1559 -t besu=/data/besu --eips-dir /data/EIPs --spec-ref "$eips" \
  | tee witness.md
grep -F "$besu" witness.md
