#!/usr/bin/env bash
# Kept so that older notes still work: the site is now started with start.sh,
# and on MariaDB (what "runserver.sh --production" did) with start.sh --mariadb.
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ "${1:-}" == "--production" ]]; then
    exec bash "$ROOT_DIR/start.sh" --mariadb
fi
exec bash "$ROOT_DIR/start.sh" "$@"
