package main

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
	"sync"
	"time"

	mqtt "github.com/eclipse/paho.mqtt.golang"
	"github.com/gorilla/mux"
)

// Transaction represents a validation record on the blockchain
type Transaction struct {
	TxHash    string    `json:"tx_hash"`
	DeviceID  string    `json:"device_id"`
	DataHash  string    `json:"data_hash"`
	Status    string    `json:"status"` // "Pending", "Confirmed"
	Timestamp time.Time `json:"timestamp"`
}

var (
	transactions []Transaction
	mu           sync.Mutex
)

var connectHandler mqtt.OnConnectHandler = func(client mqtt.Client) {
	fmt.Println("Connected to MQTT Broker")
	token := client.Subscribe("devices/+/data", 1, messagePubHandler)
	token.Wait()
	fmt.Println("Subscribed to topic: devices/+/data")
}

var messagePubHandler mqtt.MessageHandler = func(client mqtt.Client, msg mqtt.Message) {
	payload := string(msg.Payload())
	// fmt.Printf("Received message: %s from topic: %s\n", payload, msg.Topic())
	go processMessage(payload)
}

func processMessage(payload string) {
	// Parse basic JSON
	var data map[string]interface{}
	if err := json.Unmarshal([]byte(payload), &data); err != nil {
		log.Printf("Error processing message: %v", err)
		return
	}

	deviceID, _ := data["device_id"].(string)
	
	// unique hash of the data content
	hasher := sha256.New()
	hasher.Write([]byte(payload))
	dataHash := hex.EncodeToString(hasher.Sum(nil))

	// Simulate Mining / Blockchain interaction
	tx := Transaction{
		TxHash:    "", // to be generated
		DeviceID:  deviceID,
		DataHash:  dataHash,
		Status:    "Pending",
		Timestamp: time.Now(),
	}

	mu.Lock()
	transactions = append(transactions, tx)
	idx := len(transactions) - 1
	mu.Unlock()

	// Simulate confirmation time
	time.Sleep(2 * time.Second)

	// Create a fake TX Hash
	txHasher := sha256.New()
	txHasher.Write([]byte(fmt.Sprintf("%s%d", dataHash, time.Now().UnixNano())))
	txHash := hex.EncodeToString(txHasher.Sum(nil))

	mu.Lock()
	transactions[idx].TxHash = "0x" + txHash
	transactions[idx].Status = "Confirmed"
	mu.Unlock()

	fmt.Printf("Blockchain Validated: Device=%s Tx=%s\n", deviceID, "0x"+txHash[:10]+"...")
}

func getTransactions(w http.ResponseWriter, r *http.Request) {
	mu.Lock()
	defer mu.Unlock()
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(transactions)
}

func main() {
	// MQTT Setup
	opts := mqtt.NewClientOptions()
	broker := os.Getenv("MQTT_BROKER")
	if broker == "" {
		broker = "localhost"
	}
	opts.AddBroker(fmt.Sprintf("tcp://%s:1883", broker))
	opts.SetClientID("sentinelx-validator")
	opts.SetOnConnectHandler(connectHandler)
	
	client := mqtt.NewClient(opts)
	if token := client.Connect(); token.Wait() && token.Error() != nil {
		fmt.Printf("Error connecting to MQTT: %v\n", token.Error())
		// Don't exit, maybe broker is not up yet, retry logic would be better but keeping simple
	}

	// API Setup
	r := mux.NewRouter()
	r.HandleFunc("/transactions", getTransactions).Methods("GET")
	r.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, "SentinelX Blockchain Service Running")
	})

	port := ":8080"
	fmt.Printf("Blockchain Service listening on %s\n", port)
	log.Fatal(http.ListenAndServe(port, r))
}
