
#!/bin/bash

set -euo pipefail

cd "$(dirname "$0")"

echo "STEP 1: Running Python tests"

pytest --cov=app \
       --cov-report=xml \
       --cov-report=term

echo "STEP 2: Running code quality checks"

ruff check app tests

echo "STEP 3: Running Python security scan"

bandit -r app

echo "STEP 4: Auditing dependencies"

pip-audit -r requirements.txt

echo "ALL QUALITY CHECKS PASSED"

