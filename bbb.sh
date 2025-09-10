#!/usr/bin/env bash
set -euo pipefail

# Root-level maintenance script running validation.
exec ./scripts/validate.sh "$@"
