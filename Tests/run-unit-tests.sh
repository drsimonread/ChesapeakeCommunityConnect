#!/bin/bash
# Run every unit test (the tests the developers keep beside the code, in each
# app) and write a summary, app by app.
#
#   bash Tests/run-unit-tests.sh
#
# The table is printed, and saved in Tests/Results/unit-summary.md, ready to
# paste into the notes on the unit tests. Under it is a second table: how much
# of each app's code the tests ran (its "coverage"), from coverage.py.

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

if ! python -c "import coverage" 2>/dev/null; then
    # coverage.py is installed by setup.sh; without it, run the tests alone
    echo "coverage.py is not installed, so coverage is not reported. Run: bash setup.sh"
    python manage.py test --testrunner summary_runner.SummaryRunner "$@"
    exit $?
fi

# Run the tests under coverage.py, which notes every line and branch they run.
# Migrations, the tests themselves and the virtual environment are left out.
mkdir -p "$tests_dir/Results"
python -m coverage run --branch --source=. \
    --omit="*/migrations/*,*/tests/*,*/tests.py,*/test_*.py,manage.py,.venv/*,venv/*" \
    --data-file="$tests_dir/Results/.coverage" \
    manage.py test --testrunner summary_runner.SummaryRunner "$@"
tests_result=$?

python "$tests_dir/coverage_summary.py"
exit $tests_result
