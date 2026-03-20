import streamlit as st
import pandas as pd
import time
from datetime import datetime
import plotly.express as px
import threading

st.set_page_config(page_title="无人机心跳监测", layout="wide")
st.title("🚁 无人机心跳监测系统")

if 'heartbeats' not in st.session_state:
    st.session_state.heartbeats = []
if 'last_received_time' not in st.session_state:
    st.session_state.last_received_time = None
if 'running' not in st.session_state:
    st.session_state.running = False
if 'alarm' not in st.session_state:
    st.session_state.alarm = False

def send_heartbeat():
    seq = 0
    while st.session_state.running:
        seq += 1
        current_time = datetime.now()
        heartbeat = {
            '序号': seq,
            '时间': current_time,
            '时间字符串': current_time.strftime("%H:%M:%S.%f")[:-3]
        }
        st.session_state.heartbeats.append(heartbeat)
        st.session_state.last_received_time = current_time
        time.sleep(1)

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("▶️ 开始模拟"):
        st.session_state.running = True
        st.session_state.heartbeats = []
        st.session_state.alarm = False
        threading.Thread(target=send_heartbeat, daemon=True).start()
        st.success("心跳模拟已启动")
with col2:
    if st.button("⏹️ 停止模拟"):
        st.session_state.running = False
        st.warning("已停止")
with col3:
    if st.button("🔄 清除数据"):
        st.session_state.heartbeats = []
        st.session_state.last_received_time = None
        st.session_state.alarm = False
        st.rerun()

if st.session_state.running and st.session_state.last_received_time:
    time_since_last = (datetime.now() - st.session_state.last_received_time).total_seconds()
    st.session_state.alarm = time_since_last > 3

if st.session_state.alarm:
    st.error("🚨 **连接超时！** 超过3秒未收到心跳包！")
else:
    st.info("✅ 连接正常")

st.subheader("📋 最近心跳记录")
if st.session_state.heartbeats:
    df = pd.DataFrame(st.session_state.heartbeats)
    st.dataframe(df[['序号', '时间字符串']].tail(10), use_container_width=True)
else:
    st.write("暂无数据")

st.subheader("📈 心跳序号随时间变化")
if len(st.session_state.heartbeats) >= 2:
    df_chart = pd.DataFrame(st.session_state.heartbeats)
    fig = px.line(df_chart, x='时间', y='序号', title='心跳序号序列', markers=True)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("至少需要两个心跳点才能绘制折线图")

if st.session_state.heartbeats:
    st.metric("总心跳数", len(st.session_state.heartbeats))
