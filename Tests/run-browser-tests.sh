#!/bin/bash
# Run the tests that drive a real browser (the ones in Tests/Browser).
#
#   bash Tests/run-browser-tests.sh                    every browser test
#   bash Tests/run-browser-tests.sh -k Layout          the tests in one file's class
#   bash Tests/run-browser-tests.sh -k req048          the tests for one requirement
#   BROWSER=firefox bash Tests/run-browser-tests.sh    in Firefox (or BROWSER=edge)
#
# They need Selenium and Google Chrome; Tests/readme.md says how to install
# them. Where either is missing, the tests are reported as skipped.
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
python manage.py test "$tests_dir" --tag browser "$@"
