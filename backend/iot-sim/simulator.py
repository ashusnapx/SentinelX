import time
import json
import random
import threading
import paho.mqtt.client as mqtt
from faker import Faker
import os

fake = Faker()

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = 1883

class DeviceSimulator:
    def __init__(self, device_id, device_type="thermostat"):
        self.device_id = device_id
        self.device_type = device_type
        self.running = False
        self.client = mqtt.Client(client_id=device_id)
        self.thread = None

    def connect(self):
        try:
            self.client.connect(MQTT_BROKER, MQTT_PORT, 60)
            self.client.loop_start()
            print(f"Device {self.device_id} connected to MQTT broker at {MQTT_BROKER}")
        except Exception as e:
            print(f"Failed to connect {self.device_id}: {e}")

    def generate_data(self):
        if self.device_type == "thermostat":
            return {
                "device_id": self.device_id,
                "type": "thermostat",
                "temperature": round(random.uniform(18.0, 30.0), 2),
                "humidity": round(random.uniform(30.0, 60.0), 2),
                "timestamp": time.time()
            }
        elif self.device_type == "smart_lock":
            return {
                "device_id": self.device_id,
                "type": "smart_lock",
                "status": random.choice(["locked", "unlocked"]),
                "battery": random.randint(10, 100),
                "timestamp": time.time()
            }
        else:
            return {
                "device_id": self.device_id,
                "type": "generic",
                "value": random.randint(0, 100),
                "timestamp": time.time()
            }

    def run_loop(self):
        self.connect()
        while self.running:
            data = self.generate_data()
            topic = f"devices/{self.device_id}/data"
            payload = json.dumps(data)
            self.client.publish(topic, payload)
            # print(f"Published to {topic}: {payload}")
            time.sleep(5)  # Simulate data every 5 seconds
        self.client.loop_stop()
        self.client.disconnect()

    def start(self):
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self.run_loop)
            self.thread.start()

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join()

# Manager to hold instances
class SimulationManager:
    def __init__(self):
        self.simulators = {}

    def start_device(self, device_id, device_type):
        if device_id in self.simulators:
            return False, "Device already running"
        
        sim = DeviceSimulator(device_id, device_type)
        sim.start()
        self.simulators[device_id] = sim
        return True, "Device started"

    def stop_device(self, device_id):
        if device_id in self.simulators:
            self.simulators[device_id].stop()
            del self.simulators[device_id]
            return True, "Device stopped"
        return False, "Device not found"

    def get_status(self):
        return {did: sim.device_type for did, sim in self.simulators.items()}

simulation_manager = SimulationManager()
