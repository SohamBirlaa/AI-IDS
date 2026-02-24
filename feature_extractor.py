from scapy.layers.inet import IP, TCP, UDP
import time
from collections import defaultdict

# Settings
WINDOW = 5  # 5 seconds ki history check karega

# Dictionary to store history per IP
# Isme hum timestamps, packet sizes, ports aur flags ka record rakhenge
ip_history = defaultdict(lambda: {
    "timestamps": [],
    "packet_sizes": [],
    "ports": [],
    "syn_count": 0
})

def extract_features(packet):
    if not packet.haslayer(IP):
        return None

    now = time.time()
    ip_src = packet[IP].src
    stats = ip_history[ip_src]

    # --- 1. CLEANUP (Purana data delete karo jo 5s se bahar hai) ---
    # Hum scan karte hain ki kaunse timestamps expired hain
    valid_indices = [i for i, t in enumerate(stats["timestamps"]) if now - t <= WINDOW]
    
    # Sirf valid data rakhte hain
    stats["timestamps"] = [stats["timestamps"][i] for i in valid_indices]
    stats["packet_sizes"] = [stats["packet_sizes"][i] for i in valid_indices]
    stats["ports"] = [stats["ports"][i] for i in valid_indices]
    
    # SYN count ko bhi update karna zaroori hai (re-calculating for accuracy)
    # Note: Optimization ke liye aap isse differently bhi handle kar sakte hain

    # --- 2. BASIC FEATURES ---
    pkt_len = len(packet)
    protocol = 0
    src_port = 0
    dst_port = 0
    syn_flag = 0

    if packet.haslayer(TCP):
        protocol = 1
        src_port = packet[TCP].sport
        dst_port = packet[TCP].dport
        # Check if it's a SYN flag
        if packet[TCP].flags == "S":
            syn_flag = 1
    elif packet.haslayer(UDP):
        protocol = 2
        src_port = packet[UDP].sport
        dst_port = packet[UDP].dport

    # --- 3. UPDATE HISTORY ---
    stats["timestamps"].append(now)
    stats["packet_sizes"].append(pkt_len)
    stats["ports"].append(dst_port)
    if syn_flag:
        stats["syn_count"] += 1 # Iska reset logic complex hota hai, simple version:
        
    # --- 4. BEHAVIORAL CALCULATIONS (The 10 Features) ---
    current_packet_count = len(stats["timestamps"])
    total_bytes_in_window = sum(stats["packet_sizes"])
    
    # Feature Dictionary
    features = {
        "src_ip": ip_src,
        "packet_length": pkt_len,
        "protocol": protocol,
        "dst_port": dst_port,
        "syn_flag": syn_flag,
        # Sliding Window Features:
        "packet_rate": current_packet_count / WINDOW,
        "unique_ports": len(set(stats["ports"])),
        "syn_ratio": stats["syn_count"] / max(current_packet_count, 1),
        "bytes_per_sec": total_bytes_in_window / WINDOW,
        "avg_packet_size": total_bytes_in_window / max(current_packet_count, 1)
    }

    return features