#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
DOCKER_RUN="${REPO_ROOT}/docker/docker_run.sh"

if grep -q '\${pwd}' "${DOCKER_RUN}"; then
  echo "ERROR: docker_run.sh uses undefined \${pwd}" >&2
  exit 1
fi

