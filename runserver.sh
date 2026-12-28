#!/usr/bin/env bash
# Kept so that older notes still work: the site is now started with start.sh,
# and with MariaDB (what "runserver.sh --production" did) by start-mariadb.sh.
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ "${1:-}" == "--production" ]]; then
    exec bash "$ROOT_DIR/start-mariadb.sh" "$@"
fi
exec bash "$ROOT_DIR/start.sh" "$@"
