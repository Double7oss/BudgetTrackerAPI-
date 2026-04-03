#!/bin/bash
set -e

echo "========================================="
echo "  BudgetTracker API - Automated Tests"
echo "========================================="

echo ""
echo ">>> Starting services..."
docker compose up -d --build

echo ""
echo ">>> Waiting for API to be healthy..."
until docker compose exec -T api python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" 2>/dev/null; do
    echo "    API not ready yet, retrying..."
    sleep 2
done
echo "    API is healthy!"

echo ""
echo ">>> Running tests..."
docker compose --profile test run --rm --build test
TEST_EXIT=$?

echo ""
if [ $TEST_EXIT -eq 0 ]; then
    echo ">>> All tests passed! Cleaning up..."
else
    echo ">>> Some tests failed. Cleaning up..."
fi

docker compose --profile test down

echo ""
echo "========================================="
[ $TEST_EXIT -eq 0 ] && echo "  RESULT: PASSED" || echo "  RESULT: FAILED"
echo "========================================="

exit $TEST_EXIT
