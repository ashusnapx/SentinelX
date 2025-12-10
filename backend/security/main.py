from fastapi import FastAPI
from scanner import scanner
import threading
import paho.mqtt.client as mqtt
import os
import uvicorn

app = FastAPI(title="SentinelX Security Engine")

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")

# MQTT Setup
def on_connect(client, userdata, flags, rc):
    print("Security Service Connected to MQTT")
    client.subscribe("devices/+/data")

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    scanner.analyze_traffic(msg.topic, payload)

client = mqtt.Client(client_id="sentinelx-security")
client.on_connect = on_connect
client.on_message = on_message

def start_mqtt():
    try:
        client.connect(MQTT_BROKER, 1883, 60)
        client.loop_forever()
    except Exception as e:
        print(f"MQTT Connection Failed: {e}")

@app.on_event("startup")
def startup_event():
    t = threading.Thread(target=start_mqtt)
    t.daemon = True
    t.start()

@app.post("/scan/{device_id}")
def trigger_scan(device_id: str):
    return scanner.scan_device(device_id)

@app.get("/threats")
def get_threats():
    return scanner.get_threats()

@app.get("/")
def read_root():
    return {"status": "Security Engine Running"}
