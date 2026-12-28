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

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
    printf 'Usage: bash start.sh\nStarts %s on port %s. Press Ctrl+C to stop.\n' "$PROJECT_NAME" "$PORT"
    exit 0
fi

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

# the database server must be running before Django can use it
if [[ "$DATABASE" == postgresql ]] && ! pg_isready --quiet; then
    printf 'Starting PostgreSQL...\n'
    if (( EUID == 0 )); then
        service postgresql start
    else
        sudo service postgresql start
    fi
    sleep 3
fi

cd -- "$SITE_DIR"
printf 'Applying the database migrations.\n'
"$VENV_PYTHON" manage.py migrate --noinput

printf 'Starting %s on port %s. Press Ctrl+C to stop.\n' "$PROJECT_NAME" "$PORT"
exec "$VENV_PYTHON" manage.py runserver "$PORT"
