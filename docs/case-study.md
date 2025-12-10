# Case Study: Smart Grid Attack Simulation & Defense

## Scenario
A network of 500 Smart Thermostats in a commercial building is targeted by a firmware manipulation attack attempting to overheat the server room.

## 1. Attack Vector (Simulation)
- **Actor**: External Attacker
- **Method**: Compromised MQTT credential to inject false temperature readings (Reporting 15°C when actual is 35°C), hoping the AC turns off.
- **SentinelX Detection**:
  - The **IoT Simulator** receives the data stream.
  - The **Blockchain Validator** hashes the incoming packet.
  - The **Security Engine**'s anomaly detection rule flags the sudden drop in reported temperature correlated with high power usage (simulated metric).

## 2. Validation Failure
The attacker attempts to modify past logs to cover tracks.
- **Action**: Attacker modifies the MongoDB entry for `device_id: thermo-99` at `10:00 AM`.
- **System Response**:
  - The Dashboard queries the `Blockchain Service` to verify the log.
  - `SHA256(Modified Data) != Stored Hash on Smart Contract`.
  - **Result**: Data integrity check FAILS. The dashboard displays a "Tampering Detected" alert.

## 3. Results
- **Time to Detect**: < 2 seconds (Real-time stream analysis).
- **Data Integrity**: 100% (Blockchain immutable ledger identified the mismatch).
- **Compliance**: The generated report showing the tampering attempt serves as evidence for the forensic audit.

## Screenshot Evidence
(See Dashboard "Security Alerts" section)
