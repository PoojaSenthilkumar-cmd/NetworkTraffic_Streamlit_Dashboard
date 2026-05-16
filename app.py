import streamlit as st
from analyzer.parser import load_pcap
import plotly.express as px
from analyzer.rtt import calculate_rtt

st.title("Network Dashboard")
st.header("RTT Analysis")

df = load_pcap("capturedData/network_traffic_capture_5min.pcap")
df1 = calculate_rtt(df)

fig = px.line(df1, x="time", y="rtt", title="RTT Over Time" )
fig1 = px.line(df, x="time",y="jitter", title="Time vs Jitter")

mode = st.sidebar.selectbox("Choose Mode", ["Captured Traffic", "Live Traffic"])
# st.dataframe(df.head())

st.plotly_chart(fig)
st.plotly_chart(fig1)
