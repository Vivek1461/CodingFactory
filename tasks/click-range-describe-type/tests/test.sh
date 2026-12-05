#!/bin/bash
mkdir -p /logs/verifier
cd /app || { echo 0.0 > /logs/verifier/reward.txt; exit 0; }

cp /tests/test_range_describe.py /app/tests/test_range_describe.py

python -m pytest -p no:cacheprovider -q -rp > /logs/verifier/pytest.log 2>&1

python /tests/grade.py /logs/verifier/pytest.log \
  /tests/fail_to_pass.json /tests/pass_to_pass.json \
  /logs/verifier/grade_report.json > /logs/verifier/reward.txt 2>> /logs/verifier/grade_error.log
