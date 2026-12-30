#!/bin/bash
# Run every acceptance test and write a summary, requirement by requirement.
#
#   bash Tests/run-and-summarise.sh
#
# The table is printed, and saved in Tests/Results/acceptance-summary.md,
# ready to paste into the acceptance test plan and the QA lead's weekly report.
# The browser tests are left out, as they are by run-tests.sh.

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
export SUMMARY_KIND=acceptance
python manage.py test "$tests_dir" --exclude-tag browser \
    --testrunner summary_runner.SummaryRunner "$@"
