
import joblib
from colorama import Fore, init
from traffic_logger import log_packet

# Colorama initialize (Windows ke liye zaroori hai)
init(autoreset=True)

# ===== LOAD MODEL =====
try:
    model = joblib.load("model.pkl")
    ML_READY = True
    print(Fore.CYAN + "[INFO] ML model loaded with all behavioral features")
except:
    ML_READY = False
    print(Fore.YELLOW + "[INFO] Running in rule-based mode (No model.pkl found)")

def analyse(features):
    if not features:
        return

    ip = features.get("src_ip")
    label = 0 # 0 = normal, 1 = attack

    # ================= ML MODE =================
    if ML_READY:
        # NOTE: Model training ke waqt jo order tha, wahi yahan hona chahiye
        data = [[
            features["packet_length"],
            features["protocol"],
            features["dst_port"],
            features["syn_flag"],
            features["packet_rate"],
            features["unique_ports"],
            features["syn_ratio"],
            features["bytes_per_sec"],
            features["avg_packet_size"]
        ]]

        try:
            prediction = model.predict(data)[0]
            if prediction == 1:
                print(Fore.RED + f"[ML ALERT] Attack detected from {ip}")
                label = 1
            else:
                # print(Fore.GREEN + f"[ML] Normal traffic {ip}") # Optional: log har packet pe noise karta hai
                label = 0
        except Exception as e:
            print(Fore.RED + f"[ERROR] ML Prediction failed: {e}")

    # ================= RULE BASED (Fallback) =================
    else:
        # Ab hum extract_features ke naye values ka fayda uthayenge
        rate = features.get("packet_rate", 0)
        syn_ratio = features.get("syn_ratio", 0)
        unique_ports = features.get("unique_ports", 0)

        # Advanced Rules
        if rate > 100: # 100 packets per second ek strong signal hai
            print(Fore.RED + f"[ALERT] High Traffic/DDoS from {ip} (Rate: {rate:.2f})")
            label = 1

        elif syn_ratio > 0.8: # 80% se zyada packets sirf SYN hain
            print(Fore.RED + f"[ALERT] SYN Flood pattern from {ip} (Ratio: {syn_ratio:.2f})")
            label = 1

        elif unique_ports > 10: # Ek hi source se 10 se zyada alag ports
            print(Fore.RED + f"[ALERT] Port Scan detected from {ip} (Ports: {unique_ports})")
            label = 1

    # ---- SAVE DATASET ----
    # features ke saath label save karna ML training ke liye best hai
    log_packet(features, label) 


    
   
