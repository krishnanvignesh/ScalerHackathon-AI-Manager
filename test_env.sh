#!/bin/bash

BASE_URL="http://localhost:7860"

pause_step() {
  echo ""
  echo "⏳ Waiting 2 seconds..."
  sleep 2
}

echo "===== RESET ====="
curl -s -X POST "$BASE_URL/reset"
echo ""

pause_step

echo "===== STEP 1 ====="
curl -s -X POST "$BASE_URL/step" \
  -H "Content-Type: application/json" \
  -d '{
    "assignments": [
      {"task_id": 1, "worker": "alice"}
    ]
  }'
echo ""

pause_step

echo "===== STEP 2 ====="
curl -s -X POST "$BASE_URL/step" \
  -H "Content-Type: application/json" \
  -d '{
    "assignments": [
      {"task_id": 2, "worker": "bob"}
    ]
  }'
echo ""

pause_step

echo "===== STATE ====="
curl -s -X POST "$BASE_URL/state"
echo ""

pause_step

echo "===== CLOSE ====="
curl -s -X POST "$BASE_URL/close"
echo ""

# ==============================
# USER VALIDATION
# ==============================

echo ""
echo "=================================="
echo "Review the outputs above 👆"
echo "=================================="

read -p "Are the results correct? (yes/no): " user_input

if [ "$user_input" == "yes" ]; then
  echo "✅ Environment looks GOOD!"
else
  echo "❌ Something is wrong — debug needed!"
fi