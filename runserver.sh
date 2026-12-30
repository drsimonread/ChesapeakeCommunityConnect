#!/usr/bin/env bash
# Kept so that older notes still work: the site is now started with start.sh.
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ "${1:-}" == "--production" ]]; then
    export SITE_MODE=production
    shift
fi
exec bash "$ROOT_DIR/start.sh" "$@"
