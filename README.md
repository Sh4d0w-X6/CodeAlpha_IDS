# 🔐 Intrusion Detection System (IDS)

## 📌 Description
This project is a real-time Network Intrusion Detection System (IDS) built using Python and Scapy. It monitors network traffic, detects suspicious IP addresses, and generates alerts.

## 🎯 Objective
To analyze network packets and identify potential security threats in real time.

## ⚙️ Features
- Real-time packet sniffing
- Source and destination IP tracking
- Suspicious IP detection
- Alert generation for potential threats

## 🛠️ Technologies Used
- Python
- Scapy

## 🚀 How It Works
1. The system captures live network packets
2. Extracts source and destination IP addresses
3. Compares source IP with a predefined suspicious list
4. Generates alert if a match is found

## ▶️ How to Run
```bash
python ids.py