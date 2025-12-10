#!/bin/bash

# URLs
IOT_URL="http://localhost:8000"
SEC_URL="http://localhost:8001"
CHAIN_URL="http://localhost:8080"

echo "SentinalX E2E Test Suite"
echo "========================"

# 1. Check IoT Service
echo "[1] Checking IoT Simulator..."
curl -s "$IOT_URL/" | grep "IoT Simulator Running" && echo "✅ IoT Sim Online" || echo "❌ IoT Sim Offline"

# 2. Start Device
echo "[2] Starting Simulation for 'device-test-01'..."
curl -s -X POST -H "Content-Type: application/json" -d '{"device_id": "device-test-01", "device_type": "smart_lock"}' "$IOT_URL/devices/start"
echo ""

# 3. Check Blockchain Service
echo "[3] Checking Blockchain Service..."
curl -s "$CHAIN_URL/" | grep "Blockchain Service Running" && echo "✅ Blockchain Service Online" || echo "❌ Blockchain Service Offline"

# 4. Trigger Security Scan
echo "[4] Triggering Security Scan..."
SCAN_RES=$(curl -s -X POST "$SEC_URL/scan/device-test-01")
echo "Result: $SCAN_RES"

# 5. Check Dashboard (Frontend)
echo "[5] Checking Dashboard..."
curl -I -s http://localhost:3000 | grep "200" && echo "✅ Dashboard Accessible" || echo "❌ Dashboard Unreachable"

echo "------------------------"
echo "Tests Completed."
