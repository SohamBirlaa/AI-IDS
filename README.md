🛡️ AI-Powered Network Intrusion Detection System (IDS)

Shielding networks with AI: Real-time traffic analysis and threat detection.

An end-to-end cybersecurity solution that captures live network traffic, extracts behavioral features using a Sliding Window Algorithm, and classifies traffic as Normal or Attack (DDoS/SYN Flood) using a trained XGBoost Machine Learning model.

🚀 Key Features

Real-time Sniffing: Captures live IP packets using the Scapy library.
Hybrid Detection: Uses a trained XGBoost model for AI detection with a Rule-based fallback mechanism.
Behavioral Analysis: Tracks SYN Ratios, Packet Rates, and Unique Port scans over a 5-second sliding window.
Live Dashboard: A professional Streamlit interface to visualize traffic spikes and security alerts in real-time.
Master Controller: One-command system to launch both the sniffer and the dashboard simultaneously.

📂 Project Structure

├── main.py                 # Master Controller (Multiprocessing)
├── sniffer.py              # Background thread for packet capture
├── feature_extractor.py    # 5s Sliding Window feature engineering
├── detector.py             # Hybrid AI + Heuristic detection engine
├── traffic_logger.py       # Thread-safe CSV logging for dataset creation
├── model.py                # XGBoost training and evaluation script
├── app.py                  # Streamlit Dashboard for live monitoring
├── model.pkl               # Pre-trained XGBoost model
└── requirements.txt        # Project dependencies

🧠 Technical Workflow

1. Feature Extraction (feature_extractor.py)
The system doesn't just look at single packets; it analyzes behavior. It calculates:
SYN Ratio: Percentage of SYN flags (Detects SYN Flooding).
Packet Rate: Packets per second (Detects Volumetric DDoS).
Unique Ports: Number of distinct destination ports (Detects Port Scanning).

2. Detection Engine (detector.py)
The system operates in two modes:
AI Mode: Uses XGBoost to identify complex non-linear attack patterns.
Rule-based Fallback: If the model is missing, it uses hardcoded security thresholds (e.g., Rate > 100 pkt/s).

3. Training Logic (model.py)
The model is optimized using:
XGBClassifier: For high-performance gradient boosting.
Class Weighting: Adjusted for imbalanced datasets (scale_pos_weight=3.25) where attacks are less frequent than normal traffic.

📊 Performance Metrics

Accuracy: 99%+ (based on testing)
Focus: High F1-Score to minimize False Positives during heavy legitimate browsing.

🛠️ Installation & Usage

Clone the Repo:
Bash
git clone https://github.com/SohamBirlaa/AI-IDS.git
cd AI-IDS

Install Requirements:
Bash
pip install -r requirements.txt

Run the Entire System:
Start the sniffer and dashboard with a single command:
Bash
python main.py

📊 Live Dashboard Preview

The Streamlit app provides:
Traffic Composition: Real-time Pie chart of Normal vs. Attack traffic.
Intensity Spikes: Line graphs showing packet rate fluctuations.
Recent Alerts: A table of the last 10 detected threats with source details.

⚠️ Disclaimer

This tool is developed for educational and research purposes only. It is intended to help students and network admins understand AI-based security. Unauthorized use on networks without permission is strictly prohibited.

🤝 Contributing

Contributions are welcome! Future goals include:

Implementing automated IP blocking via Firewall/iptables.

Adding Slack/Email notification alerts.