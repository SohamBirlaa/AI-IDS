import logging
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

from scapy.all import sniff, IP, TCP, UDP, get_if_list
from colorama import Fore, init
from feature_extractor import extract_features
from detector import analyse

import threading
import time



init(autoreset=True)

# Global flag to control sniffer
sniffer_running = True


# ---------------- PACKET PROCESSING ---------------- #
def process_packet(packet):
    try:
        if not packet.haslayer(IP):
            return

        print(Fore.YELLOW + "\n=== Packet Captured ===")

        src = packet[IP].src
        dst = packet[IP].dst
        proto = "TCP" if packet.haslayer(TCP) else "UDP" if packet.haslayer(UDP) else "OTHER"

        print("Source IP     :", src)
        print("Destination IP:", dst)
        print("Protocol      :", proto)

        if packet.haslayer(TCP):
            print("Src Port      :", packet[TCP].sport)
            print("Dst Port      :", packet[TCP].dport)

        if packet.haslayer(UDP):
            print("Src Port      :", packet[UDP].sport)
            print("Dst Port      :", packet[UDP].dport)

        # -------- Feature Extraction -------- #
        features = extract_features(packet)
        if features:
            print("Features:", features)
            analyse(features)
            

    except Exception as e:
        print(Fore.RED + "[Packet Error]:", e)


# ---------------- SNIFF LOOP (THREAD) ---------------- #
def sniff_loop(iface_to_use):
    global sniffer_running

    while sniffer_running:
        try:
            # timeout=1 allows CTRL+C responsiveness
            sniff(prn=process_packet, store=False, iface=iface_to_use, timeout=1)
        except Exception as e:
            print(Fore.RED + "[Sniffer Error]:", e)


# ---------------- START SNIFFER ---------------- #
def start_sniffing():
    global sniffer_running

    print(Fore.RED + "Starting Packet Sniffer... Press CTRL+C to stop\n")

    iface_to_use = None
    for iface in get_if_list():
        if "Wi-Fi" in iface or "WiFi" in iface or "Wireless" in iface:
            iface_to_use = iface
            break

    if iface_to_use:
        print("Using interface:", iface_to_use)
    else:
        print(Fore.RED + "WiFi adapter not detected — using default interface")

    # Start background sniffing thread
    t = threading.Thread(target=sniff_loop, args=(iface_to_use,), daemon=True)
    t.start()

    # Main thread waits for CTRL+C
    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print(Fore.GREEN + "\nStopping sniffer...")
        sniffer_running = False
        t.join(timeout=2)
        print(Fore.GREEN + "Sniffer stopped cleanly.")


# ---------------- MAIN ---------------- #
if __name__ == "__main__":
    start_sniffing()