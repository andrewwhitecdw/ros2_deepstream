#!/bin/bash
# Verify docker_run.sh uses $(pwd) for the workdir volume mount.
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if ! grep -q -- '-v "$(pwd)":/workdir' "$SCRIPT_DIR/docker_run.sh"; then
    echo "FAIL: docker_run.sh does not use $(pwd) for the workdir volume mount" >&2
    exit 1
fi
