# CODSOFT - Task 1
# Network Packet Analyzer Demo

packets = [
    {
        "source_ip": "192.168.1.10",
        "destination_ip": "192.168.1.1",
        "protocol": "TCP",
        "size": 120
    },
    {
        "source_ip": "192.168.1.15",
        "destination_ip": "8.8.8.8",
        "protocol": "UDP",
        "size": 80
    },
    {
        "source_ip": "192.168.1.20",
        "destination_ip": "192.168.1.5",
        "protocol": "ICMP",
        "size": 64
    }
]

print("NETWORK PACKET ANALYZER")
print("-" * 40)

for i, packet in enumerate(packets, start=1):
    print(f"\nPacket {i}")
    print("Source IP:", packet["source_ip"])
    print("Destination IP:", packet["destination_ip"])
    print("Protocol:", packet["protocol"])
    print("Packet Size:", packet["size"], "bytes")
