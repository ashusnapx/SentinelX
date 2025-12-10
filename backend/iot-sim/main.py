from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from simulator import simulation_manager
import os

app = FastAPI(title="SentinelX IoT Simulator")

class DeviceStartRequest(BaseModel):
    device_id: str
    device_type: str = "thermostat"

@app.get("/")
def read_root():
    return {"status": "IoT Simulator Running", "active_devices": len(simulation_manager.simulators)}

@app.post("/devices/start")
def start_device(req: DeviceStartRequest):
    success, msg = simulation_manager.start_device(req.device_id, req.device_type)
    if not success:
        raise HTTPException(status_code=400, detail=msg)
    return {"message": msg, "device_id": req.device_id}

@app.post("/devices/stop/{device_id}")
def stop_device(device_id: str):
    success, msg = simulation_manager.stop_device(device_id)
    if not success:
        raise HTTPException(status_code=404, detail=msg)
    return {"message": msg}

@app.get("/devices")
def list_devices():
    return simulation_manager.get_status()
