# Verification Guide

This guide details how to verify the **SentinelX** platform functionality.

## 1. Unit Testing (Python Backends)
To run the automated unit tests for the IoT Simulator and Security Engine, you need `pytest` and `httpx`.

```bash
# Install test dependencies
pip install pytest httpx -r backend/iot-sim/requirements.txt -r backend/security/requirements.txt

# Run IoT Simulator Tests
pytest backend/iot-sim/tests/test_main.py

# Run Security Engine Tests
pytest backend/security/tests/test_scanner.py
```

## 2. End-to-End Integration Test
This test requires the full Docker stack to be running.

```bash
# 1. Start Infrastructure
docker-compose up -d

# 2. Wait 10-15 seconds for services to initialize

# 3. Run the automated flow
./integration_tests/test_flow.sh
```

**Expected Output:**
```
[1] Checking IoT Simulator...
✅ IoT Sim Online
[2] Starting Simulation for 'device-test-01'...
...
[4] Triggering Security Scan...
...
[5] Checking Dashboard...
✅ Dashboard Accessible
```

## 3. Manual Browser Verification
- Open [http://localhost:3000](http://localhost:3000).
- Check if the "Active Devices" count increases after running the test script.
- Verify that "Security Alerts" appear in the dashboard list.
