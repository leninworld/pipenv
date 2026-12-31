#!/usr/bin/env bash
# Measurement only: unit-coverage.sh with the config as a parameter.
set -eu
config="$1"; report="$2"
export PIPENV_COVERAGE_ROOT="$PWD"
mkdir -p "$report"
start=$SECONDS
status=0
python -m pytest tests/unit -q --override-ini="addopts=-ra" \
  --junitxml="$report/junit.xml" --cov --cov-config="$config" \
  --cov-report="json:$report/coverage.json" --cov-report="html:$report/html" || status=$?
echo "$((SECONDS - start))" > "$report/seconds.txt"
echo "$status" > "$report/status.txt"
find . -maxdepth 1 -name '.coverage*' > "$report/leftover.txt"
