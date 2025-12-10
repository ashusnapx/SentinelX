import random
import time
import json

class SecurityScanner:
    def __init__(self):
        self.threats = []

    def scan_device(self, device_id):
        # Simulate scanning process
        time.sleep(2)
        vulnerabilities = []
        
        # Randomly assign vulnerabilities for demo
        val = random.random()
        if val > 0.7:
            vulnerabilities.append({"severity": "HIGH", "type": "Default Password", "description": "Device is using default admin/admin credentials."})
        if val > 0.5:
            vulnerabilities.append({"severity": "MEDIUM", "type": "Unencrypted Traffic", "description": "Communication detected over HTTP instead of HTTPS."})
        if val > 0.8:
            vulnerabilities.append({"severity": "CRITICAL", "type": "Remote Code Execution", "description": "Buffer overflow vulnerability in firmware v1.0."})
            
        return {
            "device_id": device_id,
            "scan_time": time.time(),
            "vulnerabilities": vulnerabilities,
            "score": 100 - (len(vulnerabilities) * 20)
        }

    def analyze_traffic(self, topic, payload):
        try:
            data = json.loads(payload)
            # Simple anomaly detection rules
            if data.get("type") == "thermostat" and data.get("temperature", 0) > 28.0:
                 self.log_threat(data["device_id"], "High Temperature Alert - Potential Overheating")
            
            if data.get("type") == "smart_lock" and data.get("battery", 100) < 15:
                 self.log_threat(data["device_id"], "Low Battery Risk - Security Failure Imminent")

        except Exception as e:
            print(f"Error analyzing traffic: {e}")

    def log_threat(self, device_id, message):
        threat = {
            "device_id": device_id,
            "message": message,
            "timestamp": time.time(),
            "status": "Active"
        }
        # Avoid duplicate spam
        if not any(t["device_id"] == device_id and t["message"] == message for t in self.threats):
            self.threats.append(threat)
            print(f"THREAT DETECTED: {message} on {device_id}")

    def get_threats(self):
        return self.threats

scanner = SecurityScanner()
