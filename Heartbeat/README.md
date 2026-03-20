\# 无人机心跳监测系统



\## 功能

\- 模拟无人机每秒发送心跳包（序号+时间）

\- 地面站接收，3秒未收到则报警

\- 实时折线图展示心跳序号随时间变化

\- 使用Streamlit部署



\## 本地运行

```bash

pip install -r requirements.txt

streamlit run app.py

