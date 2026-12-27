#!/bin/bash
# Run every unit test (the tests the developers keep beside the code, in each
# app) and write a summary, app by app.
#
#   bash Tests/run-unit-tests.sh
#
# The table is printed, and saved in Tests/Results/unit-summary.md, ready to
# paste into the notes on the unit tests.

tests_dir="$(cd "$(dirname "$0")" && pwd)"
project_dir="$tests_dir/../cccSite"

if [ -z "$VIRTUAL_ENV" ]; then
    for candidate in "$project_dir/.venv" "$project_dir/../.venv"; do
        if [ -f "$candidate/bin/activate" ]; then
            source "$candidate/bin/activate"
            break
        fi
    done
fi

cd "$project_dir"
export PYTHONPATH="$tests_dir${PYTHONPATH:+:$PYTHONPATH}"
export SUMMARY_KIND=unit
python manage.py test --testrunner summary_runner.SummaryRunner "$@"
