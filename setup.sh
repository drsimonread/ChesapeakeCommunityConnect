#!/usr/bin/env bash
# Set up this project on a development VM, or bring it up to date after a pull.
#
#   bash setup.sh
#
# It is safe to run again at any time. This file is the same in both team
# repositories (CDSpecCollab and ChesapeakeCommunityConnect); everything that
# differs between the two projects is in project.conf, beside it.
set -euo pipefail

usage() {
    cat <<'EOF'
Usage: bash setup.sh [--skip-system-packages]

  1. installs the system packages the project needs (asks for your password);
  2. installs the project's version of Python, and makes a virtual environment;
  3. installs the Python packages listed in requirements.txt;
  4. makes your .env file, with a secret key of your own, if you have none;
  5. sets up the database;
  6. applies the database migrations.

  --skip-system-packages  Leave out step 1 (the packages must already be there).
  -h, --help              Show this help and change nothing.
EOF
}

SKIP_SYSTEM_PACKAGES=false
for argument in "$@"; do
    case "$argument" in
        --skip-system-packages) SKIP_SYSTEM_PACKAGES=true ;;
        -h|--help) usage; exit 0 ;;
        *) printf 'Unknown option: %s\n' "$argument" >&2; usage >&2; exit 2 ;;
    esac
done

trap 'printf "\nSet-up stopped at line %s. Put right the error above, then run bash setup.sh again.\n" "$LINENO" >&2' ERR

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=project.conf
source "$ROOT_DIR/project.conf"
SITE_DIR="$ROOT_DIR/$SITE_FOLDER"
VENV_DIR="$SITE_DIR/.venv"
VENV_PYTHON="$VENV_DIR/bin/python"

if [[ ! -f "$SITE_DIR/manage.py" || ! -f "$SITE_DIR/requirements.txt" ]]; then
    printf 'Cannot find the project in %s. Keep setup.sh in the top folder of the repository.\n' "$SITE_DIR" >&2
    exit 1
fi

# Commands that need administrator rights are run through sudo, unless we are already root.
SUDO=()
if (( EUID != 0 )); then
    SUDO=(sudo)
fi

# Run a command as the database's own administrator, the system user "postgres".
as_postgres() {
    if (( EUID == 0 )); then
        runuser -u postgres -- "$@"
    else
        sudo -u postgres "$@"
    fi
}

# Read one value from the .env file (the text after NAME=).
env_value() {
    grep -E "^$1=" "$SITE_DIR/.env" | tail -n 1 | cut -d= -f2- || true
}

# Write one value into the .env file, replacing the line that starts NAME=.
set_env_value() {
    if grep -qE "^$1=" "$SITE_DIR/.env"; then
        sed -i "s|^$1=.*|$1=$2|" "$SITE_DIR/.env"
    else
        printf '%s=%s\n' "$1" "$2" >> "$SITE_DIR/.env"
    fi
}

printf 'Setting up %s.\n' "$PROJECT_NAME"

# ---- 1. system packages ----------------------------------------------------
if [[ "$SKIP_SYSTEM_PACKAGES" == false ]]; then
    printf '\n1. Installing system packages...\n'
    PACKAGES=(git curl ca-certificates $SYSTEM_PACKAGES)
    if [[ "$DATABASE" == postgresql ]]; then
        PACKAGES+=(postgresql)
    fi
    "${SUDO[@]}" apt-get update
    "${SUDO[@]}" apt-get install -y "${PACKAGES[@]}"
else
    printf '\n1. Leaving the system packages as they are.\n'
fi

# ---- 2. Python and the virtual environment ---------------------------------
# "uv" fetches the exact version of Python the project uses, whatever version the VM came with.
printf '\n2. Installing Python %s and making the virtual environment...\n' "$PYTHON_VERSION"
export PATH="$HOME/.local/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi
uv python install "$PYTHON_VERSION"
if [[ -x "$VENV_PYTHON" ]] && ! "$VENV_PYTHON" --version 2>/dev/null | grep -q "Python $PYTHON_VERSION\."; then
    printf 'The virtual environment was made with another version of Python; making it again.\n'
    rm -rf -- "$VENV_DIR"
fi
if [[ ! -x "$VENV_PYTHON" ]]; then
    uv venv --python "$PYTHON_VERSION" --seed "$VENV_DIR"
fi

# ---- 3. Python packages ----------------------------------------------------
printf '\n3. Installing the Python packages...\n'
"$VENV_PYTHON" -m pip install --quiet --upgrade pip
"$VENV_PYTHON" -m pip install --quiet -r "$SITE_DIR/requirements.txt"
if [[ -f "$ROOT_DIR/Tests/requirements-browser.txt" ]]; then
    # what the tests in Tests/Browser need, beyond what the site itself needs
    "$VENV_PYTHON" -m pip install --quiet -r "$ROOT_DIR/Tests/requirements-browser.txt"
fi

# ---- 4. your .env file -----------------------------------------------------
if [[ ! -e "$SITE_DIR/.env" ]]; then
    printf '\n4. Making %s from .env.example, with a secret key of your own...\n' "$SITE_FOLDER/.env"
    (umask 077; cp -- "$SITE_DIR/.env.example" "$SITE_DIR/.env")
    set_env_value DJANGO_SECRET_KEY "$("$VENV_PYTHON" -c 'import secrets; print(secrets.token_urlsafe(50))')"
else
    printf '\n4. Keeping your %s as it is.\n' "$SITE_FOLDER/.env"
fi

# ---- 5. the database -------------------------------------------------------
if [[ "$DATABASE" == postgresql ]]; then
    printf '\n5. Setting up the PostgreSQL database...\n'
    if ! pg_isready --quiet; then
        "${SUDO[@]}" service postgresql start
        sleep 3
    fi
    DATABASE_PASSWORD="$(env_value POSTGRES_PASSWORD)"
    if [[ -z "$DATABASE_PASSWORD" || "$DATABASE_PASSWORD" == "$DATABASE_PASSWORD_PLACEHOLDER" ]]; then
        # no password chosen yet: make one, and keep it in .env, where Django reads it
        DATABASE_PASSWORD="$("$VENV_PYTHON" -c 'import secrets; print(secrets.token_urlsafe(24))')"
        set_env_value POSTGRES_PASSWORD "$DATABASE_PASSWORD"
    fi
    # give the database's own administrator the password that Django will use
    as_postgres psql --quiet -c "ALTER USER postgres WITH PASSWORD '$DATABASE_PASSWORD';"
else
    printf '\n5. The database is a single file (SQLite), which Django makes by itself.\n'
fi

# ---- 6. migrations ---------------------------------------------------------
printf '\n6. Applying the database migrations...\n'
cd -- "$SITE_DIR"
if ! "$VENV_PYTHON" manage.py migrate --noinput; then
    printf '\nThe migrations could not be applied to your database.\n' >&2
    printf 'If the message above says "InconsistentMigrationHistory", the project'"'"'s migrations have been\n' >&2
    printf 'rebuilt since your database was made, and a development database has to be made afresh.\n' >&2
    printf 'Your team'"'"'s notes on the change say how; nothing has been deleted.\n' >&2
    exit 1
fi

printf '\nSet-up is complete. Start the site with: bash start.sh\n'
printf 'Then open http://127.0.0.1:%s/ in your browser.\n' "$PORT"
