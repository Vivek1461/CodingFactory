#!/bin/bash
mkdir -p /logs/verifier
cd /app || { echo 0.0 > /logs/verifier/reward.txt; exit 0; }

cp /tests/test_bytesize.py /app/tests/test_bytesize.py

python -m pytest -p no:cacheprovider -q \
  --junitxml=/logs/verifier/junit.xml > /logs/verifier/pytest.log 2>&1

python /tests/grade.py /logs/verifier/junit.xml \
  /tests/fail_to_pass.json /tests/pass_to_pass.json > /logs/verifier/reward.txt