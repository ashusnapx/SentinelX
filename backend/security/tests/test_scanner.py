from scanner import scanner

def test_scanner_logic():
    # Test scan
    result = scanner.scan_device("test-lock-01")
    assert result["device_id"] == "test-lock-01"
    assert "score" in result
    assert "vulnerabilities" in result

def test_threat_logging():
    # Clear threats
    scanner.threats = []
    
    # Simulate high temp threat
    payload = '{"device_id": "heat-1", "type": "thermostat", "temperature": 35.0}'
    scanner.analyze_traffic("devices/heat-1/data", payload)
    
    threats = scanner.get_threats()
    assert len(threats) > 0
    assert threats[0]["device_id"] == "heat-1"
    assert "Overheating" in threats[0]["message"]
