#!/usr/bin/env bash
# Start this project's development server, using what setup.sh set up.
#
#   bash start.sh
#
# Press Ctrl+C to stop it. This file is the same in both team repositories
# (CDSpecCollab and ChesapeakeCommunityConnect); everything that differs
# between the two projects is in project.conf, beside it.
set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=project.conf
source "$ROOT_DIR/project.conf"
SITE_DIR="$ROOT_DIR/$SITE_FOLDER"
VENV_PYTHON="$SITE_DIR/.venv/bin/python"

case "${1:-}" in
    -h|--help)
        printf 'Usage: bash start.sh [--mariadb]\n'
        printf 'Starts %s on port %s. Press Ctrl+C to stop.\n' "$PROJECT_NAME" "$PORT"
        printf '  --mariadb  Run on MariaDB, as the finished site does (set it up first: bash setup.sh --mariadb).\n'
        printf '             Without it, the database is the one SITE_MODE in %s chooses: the SQLite file, unless\n' "$SITE_FOLDER/.env"
        printf '             that says production.\n'
        exit 0 ;;
    --mariadb) export SITE_MODE=production ;;
    "") ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; exit 2 ;;
esac

if [[ ! -x "$VENV_PYTHON" ]]; then
    printf 'The virtual environment is missing. Run bash setup.sh first.\n' >&2
    exit 1
fi
if ! "$VENV_PYTHON" --version | grep -q "Python $PYTHON_VERSION\."; then
    printf 'The project now uses Python %s. Run bash setup.sh to bring your VM up to date.\n' "$PYTHON_VERSION" >&2
    exit 1
fi
if [[ ! -e "$SITE_DIR/.env" ]]; then
    printf 'Your %s file is missing. Run bash setup.sh first.\n' "$SITE_FOLDER/.env" >&2
    exit 1
fi

cd -- "$SITE_DIR"

# ask Django which database it is about to use; a MariaDB server on this machine must be running first
DATABASE_IN_USE="$("$VENV_PYTHON" manage.py shell -c 'from django.conf import settings
database = settings.DATABASES["default"]
print(database["ENGINE"].rsplit(".", 1)[-1], database.get("HOST") or "")' | tail -n 1)"
if [[ "$DATABASE_IN_USE" == mysql\ 127.0.0.1 || "$DATABASE_IN_USE" == mysql\ localhost ]]; then
    if (( EUID == 0 )); then
        SUDO=()
    else
        SUDO=(sudo)
    fi
    if ! "${SUDO[@]}" mariadb-admin ping --silent >/dev/null 2>&1; then
        printf 'Starting MariaDB...\n'
        "${SUDO[@]}" service mariadb start
        sleep 3
    fi
fi

printf 'Applying the database migrations.\n'
"$VENV_PYTHON" manage.py migrate --noinput

printf 'Starting %s on port %s. Press Ctrl+C to stop.\n' "$PROJECT_NAME" "$PORT"
exec "$VENV_PYTHON" manage.py runserver "$PORT"
