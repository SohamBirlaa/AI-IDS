'''import subprocess
import multiprocessing
import time
import os
import sys

def run_sniffer():
    """Sniffer ko background mein chalane ke liye function"""
    print("🚀 [System] Starting Packet Sniffer...")
    # sniffer.py ko normal python se run karenge
    subprocess.run([r"venv\Scripts\python.exe", "sniffer.py"])

def run_dashboard():
    """Streamlit Dashboard ko chalane ke liye function"""
    print("📊 [System] Launching Dashboard...")
    # streamlit run app.py command ko execute karenge
    
    subprocess.run([r"venv\Scripts\streamlit.exe", "run", "app.py"])

if __name__ == "__main__":
    print("🛡️  AI-IDS CONTROL CENTER  🛡️")
    print("-" * 30)

    # 1. Background Process: Sniffer
    sniffer_proc = multiprocessing.Process(target=run_sniffer)
    
    # 2. Foreground Process: Dashboard
    dashboard_proc = multiprocessing.Process(target=run_dashboard)

    try:
        # Dono ko start karo
        sniffer_proc.start()
        time.sleep(2) # Dashboard ko thoda time do sniffer ke baad
        dashboard_proc.start()

        # Jab tak processes chal rahe hain, main thread wait karega
        sniffer_proc.join()
        dashboard_proc.join()

    except KeyboardInterrupt:
        print("\n🛑 [System] Shutting down AI-IDS...")
        sniffer_proc.terminate()
        dashboard_proc.terminate()
        print("✅ Done.")

'''
import subprocess
import multiprocessing
import time
import os
import sys

def run_sniffer():
    """Background mein sniffer chalane ke liye"""
    # Path ko dynamically build karna taaki error na aaye
    python_path = os.path.join("venv", "Scripts", "python.exe")
    print("🚀 [System] Starting Packet Sniffer...")
    try:
        subprocess.run([python_path, "sniffer.py"])
    except Exception as e:
        print(f"❌ [Error] Sniffer failed: {e}")

def run_dashboard():
    """Streamlit Dashboard launch karne ke liye"""
    streamlit_path = os.path.join("venv", "Scripts", "streamlit.exe")
    print("📊 [System] Launching Dashboard...")
    try:
        # shell=True Windows par Streamlit ke liye better rehta hai
        subprocess.run([streamlit_path, "run", "app.py"], shell=True)
    except Exception as e:
        print(f"❌ [Error] Dashboard failed: {e}")

if __name__ == "__main__":
    # Windows Multiprocessing Support
    multiprocessing.freeze_support()
    
    print("\n" + "="*40)
    print("🛡️  AI-IDS MASTER CONTROL CENTER  🛡️")
    print("="*40 + "\n")

    # Background aur Foreground processes define karna
    sniffer_proc = multiprocessing.Process(target=run_sniffer)
    dashboard_proc = multiprocessing.Process(target=run_dashboard)

    try:
        # 1. Start Sniffer
        sniffer_proc.start()
        
        # 2. Wait for 3 seconds taaki sniffer initialize ho jaye
        time.sleep(3)
        
        # 3. Start Dashboard
        dashboard_proc.start()

        # Keep the main script alive
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n\n🛑 [System] Shutting down AI-IDS... Please wait.")
        # Cleanly terminate both processes
        sniffer_proc.terminate()
        dashboard_proc.terminate()
        
        # Windows par force kill ke liye (optional)
        sniffer_proc.join(timeout=2)
        dashboard_proc.join(timeout=2)
        
        print("✅ System Stopped Cleanly. Good Luck!")
        sys.exit(0)