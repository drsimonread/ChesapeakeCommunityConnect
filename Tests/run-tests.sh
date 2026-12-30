#!/bin/bash
# Run the requirement tests.
#
#   bash Tests/run-tests.sh                 every test
#   bash Tests/run-tests.sh -k Req012       the tests for one requirement
#   bash Tests/run-tests.sh -k Moderation   the tests in one directory
#   SHOW_NOT_YET_BUILT=1 bash Tests/run-tests.sh -k Req012
#                                           also show why "not yet built" tests fail
#
# It works from any directory. Anything after the script's name is passed to
# Django's test command.

# Stop at the first command that fails.
set -e

# The directory this script is in (Tests), and the Django project beside it.
tests_dir="$(cd "$(dirname "$0")" && pwd)"
project_dir="$tests_dir/../cccSite"

# Use the project's virtual environment if none is active. It is called
# .venv, and is either inside the Django project or beside it.
if [ -z "$VIRTUAL_ENV" ]; then
    for candidate in "$project_dir/.venv" "$project_dir/../.venv"; do
        if [ -f "$candidate/bin/activate" ]; then
            source "$candidate/bin/activate"
            break
        fi
    done
fi

cd "$project_dir"
# The tests in Tests/Browser need a browser, so they have a script of their
# own (run-browser-tests.sh) and are left out here.
python manage.py test "$tests_dir" --exclude-tag browser "$@"
