#!/usr/bin/env bash
set -euo pipefail

# Root-level startup script invoking repository setup.
exec ./scripts/dev_setup.sh "$@"
