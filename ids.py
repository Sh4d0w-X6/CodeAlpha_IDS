from scapy.all import sniff, IP

# List of suspicious IPs
suspicious_ips = ["192.168.1.7"]

def detect_packet(packet):
    if packet.haslayer(IP):
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst

        print(f"📦 Packet: {ip_src} -> {ip_dst}")

        # Check for suspicious IP
        if ip_src in suspicious_ips:
            print("⚠️ ALERT: Suspicious activity detected from", ip_src)

def start_ids():
    print("🚀 Starting Intrusion Detection System (Real-Time)...")
    print("🔍 Monitoring network traffic...\n")

    # Real-time sniffing (no count limit)
    sniff(prn=detect_packet, store=False)

if __name__ == "__main__":
    start_ids()