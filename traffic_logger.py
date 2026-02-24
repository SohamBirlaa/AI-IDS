
import csv
import os

FILE = "dataset/live_traffic_1.csv"

# Ensure folder exists
os.makedirs("dataset", exist_ok=True)

# --- 1. NEW HEADER (Matching all 9 extracted features + label) ---
# Note: Hum 'src_ip' ko CSV mein nahi daal rahe kyunki ML model IP address 
# ko process nahi kar sakta (sirf numbers chahiye hote hain).
header = [
    "packet_length",
    "protocol",
    "dst_port",
    "syn_flag",
    "packet_rate",
    "unique_ports",
    "syn_ratio",
    "bytes_per_sec",
    "avg_packet_size",
    "label"
]

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)

def log_packet(features, label):
    if not features:
        return

    # --- 2. MATCHING ROW (Order must be exactly same as header) ---
    try:
        row = [
            features.get("packet_length", 0),
            features.get("protocol", 0),
            features.get("dst_port", 0),
            int(features.get("syn_flag", 0)),
            features.get("packet_rate", 0),
            features.get("unique_ports", 0),
            features.get("syn_ratio", 0),
            features.get("bytes_per_sec", 0),
            features.get("avg_packet_size", 0),
            label  # 0 or 1
        ]

        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(row)
            
    except Exception as e:
        print(f"[ERROR] Logging failed: {e}")