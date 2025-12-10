# 🛡️ SentinelX: The Future of IoT Security

![SentinelX Dashboard](docs/hero_dashboard.png)

> **"Where Blockchain Integrity meets AI-Driven Security for the Internet of Things."**

---

## 🌟 Why is this Project "Out of the World"?
SentinelX is not just another dashboard; it is a **next-generation security ecosystem**. Traditional IoT security relies on centralized servers that can be hacked or manipulated. SentinelX changes the game by introducing **DePIN (Decentralized Physical Infrastructure Network)** concepts:

1.  **Immutable Truth via Blockchain** 🔗
    *   Every single data packet sent by a device (Temperature, Heartbeat, Access Logs) is **hashed and anchored** to a local Ethereum Blockchain.
    *   **Impact**: Even if a hacker compromises the database, they cannot change the history. The blockchain will reject any tampered data immediately.

2.  **AI-Powered Threat Engine** 🤖
    *   Instead of waiting for an attack, our **Security Engine** proactively scans devices using heuristic analysis.
    *   It detects anomalies like "Simultaneous logins from different continents" or "Temperature spikes correlating with CPU usage" (Crypto-jacking detection).

3.  **Hyper-Scalable Architecture** 🚀
    *   Built with **Go (Golang)** for the high-performance blockchain validator and **FastAPI** for asynchronous device simulation.
    *   Fully containerized with **Docker** and **Kubernetes** ready.

---

## 🏗️ Project Architecture

```mermaid
graph TD
    subgraph "Device Layer"
        IoT[IoT Simulator] -->|MQTT| Broker[Mosquitto Broker]
    end

    subgraph "Core Backend"
        Broker -->|Sub| Sec[Security Engine (Python)]
        Broker -->|Sub| Chain[Blockchain Validator (Go)]
        
        Sec -->|Alerts| DB[(PostgreSQL)]
        Chain -->|Hashes| SmartContract[Ethereum/Ganache]
        Chain -->|Tx Status| DB
    end

    subgraph "Presentation"
        Frontend[React Dashboard] -->|API| Sec
        Frontend -->|API| IoT
        Frontend -->|API| Chain
    end
```

---

## 🚀 Step-by-Step Usage Guide

Follow these steps to deploy your own SentinelX node.

### Prerequisites
*   **Docker Desktop** (Must be installed and running)
*   **Git**

### Phase 1: Deployment

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/ashusnapx/SentinelX.git
    cd SentinelX
    ```

2.  **Launch the Universe (Start Services)**
    Run the following command to build and start all microservices, databases, and the frontend.
    ```bash
    docker-compose up --build
    ```
    *Wait for about 30-60 seconds for the "Blockchain Service" to mine the genesis block and services to stabilize.*

### Phase 2: Seeing the Magic

3.  **Access the Command Center**
    Open your browser and navigate to:
    👉 **[http://localhost:3000](http://localhost:3000)**

    You will see the Dashboard with empty stats initially.

4.  **Simulate an IoT Device**
    Open a new terminal window and run this command to turn on a virtual "Smart Thermostat":
    ```bash
    curl -X POST http://localhost:8000/devices/start \
         -H "Content-Type: application/json" \
         -d '{"device_id": "thermo-alpha-01", "device_type": "thermostat"}'
    ```
    
    👀 **Watch the Dashboard**: You will see "Active Devices" jump to **1**.

5.  **Trigger a Blockchain Transaction**
    The device is now sending data every 5 seconds.
    *   Go to the **"Blockchain Tx"** panel on the dashboard.
    *   You will see new Transactions appearing with Status **"Pending"** -> **"Confirmed"**. This is the Go service writing data hashes to the Smart Contract!

### Phase 3: Attack Simulation

6.  **Simulate a Security Threat**
    Let's simulate a "High Temperature" anomaly that indicates a potential battery fire or hack.
    
    *   We will send a manual payload via the Simulator API (or let the randomizer trigger it eventually).
    *   Run the specific **Security Scan** manually:
    ```bash
    curl -X POST http://localhost:8001/scan/thermo-alpha-01
    ```
    
    🚨 **Check Dashboard**: A red **"Threat Detected"** alert will appear in the Security Alerts panel.

---

## 📂 Project Structure

*   **`/backend/iot-sim`**: Python FastAPI app simulating thousands of devices.
*   **`/backend/blockchain`**: High-performance Go service for ledger interaction.
*   **`/backend/security`**: Intelligent Scanner detecting OWASP Top 10 IoT threats.
*   **`/frontend`**: React + TailwindCSS providing the "Glassmorphic" UI.
*   **`/smart-contracts`**: Solidity code ensuring data immutability.

---

## 🎓 For Recruiters / Developers
SentinelX demonstrates mastery in:
*   **Microservices Orchestration** (Docker/K8s)
*   **Polyglot Programming** (Python + Go + JS + Solidity)
*   **Web3 Integration** (Ethereum Smart Contracts)
*   **Real-time Data Processing** (MQTT Pub/Sub)

---

**Built with ❤️ by Ashutosh**
