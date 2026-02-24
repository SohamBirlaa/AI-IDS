import streamlit as st
import pandas as pd
import plotly.express as px
import os
import time

# Page Configuration - Browser tab ka naam aur layout
st.set_page_config(page_title="AI Cyber Shield", layout="wide", page_icon="🛡️")

# Styling: Dashboard ko dark aur professional look dene ke liye
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    div.stMetric { background-color: #1c2128; border: 1px solid #30363d; padding: 15px; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ AI Network Guardian - Live Traffic Monitor")

# Function: CSV se data load karna (Safely)
def load_data():
    FILE_PATH = "dataset/live_traffic_1.csv"
    if os.path.exists(FILE_PATH):
        try:
            # Hum sirf last 2000 rows read karenge taaki dashboard fast chale
            df = pd.read_csv(FILE_PATH)
            return df
        except Exception as e:
            return pd.DataFrame()
    return pd.DataFrame()

# Main logic
df = load_data()

if not df.empty:
    # --- 1. Top Metrics (Summary) ---
    total_packets = len(df)
    total_attacks = len(df[df['label'] == 1])
    
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Packets Captured", total_packets)
    m2.metric("Attacks Detected", total_attacks, delta=f"{total_attacks}", delta_color="inverse")
    m3.metric("Normal Traffic", total_packets - total_attacks)
    m4.metric("Risk Status", "SECURE" if total_attacks == 0 else "THREATS DETECTED")

    st.divider()

    # --- 2. Live Graphs Section ---
    g1, g2 = st.columns(2)
    
    with g1:
        st.subheader("📊 Traffic Composition")
        # Pie chart jo Normal vs Attack ka ratio dikhaye
        fig_pie = px.pie(df, names='label', 
                         title='Traffic Ratio (0: Normal, 1: Attack)',
                         color='label',
                         color_discrete_map={0:'#2ea043', 1:'#da3633'})
        st.plotly_chart(fig_pie, use_container_width=True)

    with g2:
        st.subheader("📈 Traffic Intensity (Spikes)")
        # Line chart jo packet_rate ke uchal-kood dikhaye
        # Last 100 rows trend dekhne ke liye kaafi hain
        fig_line = px.line(df.tail(100), y='packet_rate', 
                           title='Live Packet Rate Spikes',
                           labels={'index': 'Time Step', 'packet_rate': 'Packets/Sec'})
        fig_line.update_traces(line_color='#58a6ff')
        st.plotly_chart(fig_line, use_container_width=True)

    # --- 3. Recent Alerts Section ---
    st.subheader("🚨 Recent Security Alerts (Attacks)")
    attacks_df = df[df['label'] == 1].tail(10)
    
    if not attacks_df.empty:
        # Attacks ko table mein dikhana
        st.warning(f"Recent {len(attacks_df)} attack patterns detected below:")
        st.table(attacks_df[['dst_port', 'packet_rate', 'syn_ratio', 'avg_packet_size']])
    else:
        st.success("Everything looks clean. No active threats detected!")

    # --- 4. Raw Logs (Hidden by default) ---
    with st.expander("🔍 View Raw Traffic Logs (Last 50 Packets)"):
        st.dataframe(df.tail(50), use_container_width=True)

else:
    st.info("Waiting for data from 'sniffer.py'... Dashbord refresh ho raha hai.")

# Dashboard Auto-refresh har 2 second mein
time.sleep(2)
st.rerun()