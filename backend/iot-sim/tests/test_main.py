from fastapi.testclient import TestClient
from main import app
from simulator import simulation_manager

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "IoT Simulator Running" in response.json()["status"]

def test_start_stop_device():
    # Start
    resp_start = client.post("/devices/start", json={"device_id": "test-dev-1", "device_type": "thermostat"})
    assert resp_start.status_code == 200
    assert resp_start.json()["device_id"] == "test-dev-1"
    
    # Check status
    assert "test-dev-1" in simulation_manager.get_status()

    # Stop
    resp_stop = client.post("/devices/stop/test-dev-1")
    assert resp_stop.status_code == 200
    
    # Check status again
    assert "test-dev-1" not in simulation_manager.get_status()
