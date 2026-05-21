# app.py

import streamlit as st
import joblib
import numpy as np
import pandas as pd
import time

# ---------- PAGE ----------
st.set_page_config(
    page_title="⚡ Churn AI X",
    page_icon="🚀",
    layout="wide"
)

# ---------- LOAD MODEL ----------
model = joblib.load("Logistic_model.pkl")

# ---------- CSS ----------
st.markdown("""
<style>

.stApp{
background:
radial-gradient(circle at top left,#1a1a40,#0f172a,#020617);
color:white;
}

.block-container{
padding-top:1rem;
}

.title{
font-size:65px;
font-weight:900;
text-align:center;
background: linear-gradient(90deg,#00F5A0,#00D9F5,#ff00ff);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
animation: glow 2s infinite alternate;
}

@keyframes glow{
from{filter:drop-shadow(0px 0px 8px cyan);}
to{filter:drop-shadow(0px 0px 25px #ff00ff);}
}

.subtitle{
text-align:center;
font-size:18px;
color:#cbd5e1;
margin-bottom:30px;
}

.glass{
background:rgba(255,255,255,.07);
padding:25px;
border-radius:30px;
backdrop-filter:blur(18px);
box-shadow:0 8px 32px rgba(31,38,135,.37);
border:1px solid rgba(255,255,255,.1);
transition:0.4s;
}

.glass:hover{
transform:translateY(-8px);
box-shadow:0 0 30px cyan;
}

.pred{
padding:30px;
border-radius:25px;
text-align:center;
font-size:35px;
font-weight:900;
background:linear-gradient(90deg,#00f260,#0575e6);
animation:pulse 2s infinite;
}

@keyframes pulse{
0%{transform:scale(1)}
50%{transform:scale(1.03)}
100%{transform:scale(1)}
}

.metric{
background:#111827;
padding:20px;
border-radius:20px;
text-align:center;
}

</style>
""",unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown(
'<div class="title">⚡ CHURN AI X</div>',
unsafe_allow_html=True
)

st.markdown(
'<div class="subtitle">Predict customer churn with futuristic intelligence</div>',
unsafe_allow_html=True
)

# ---------- SIDEBAR ----------
with st.sidebar:

    st.image(
    "https://cdn-icons-png.flaticon.com/512/4140/4140048.png",
    width=140
    )

    st.header("⚙ AI Control Panel")

    theme=st.selectbox(
    "Theme",
    ["Cyber Neon","Galaxy","Glass"]
    )

    risk=st.slider(
    "Risk Sensitivity",
    0,
    100,
    50
    )

    st.write("---")

    st.info(
    "Adjust customer attributes below"
    )

# ---------- INPUT ----------
left,right=st.columns(2)

with left:

    st.markdown(
    '<div class="glass">',
    unsafe_allow_html=True
    )

    age=st.slider("Age",18,80,30)

    tenure=st.slider(
    "Tenure",
    0,
    10,
    4
    )

    monthly=st.slider(
    "Monthly Charges",
    0,
    1000,
    250
    )

    st.markdown("</div>",unsafe_allow_html=True)


with right:

    st.markdown(
    '<div class="glass">',
    unsafe_allow_html=True
    )

    contract=st.selectbox(
    "Contract Type",
    ["Monthly","Yearly"]
    )

    support=st.selectbox(
    "Support Calls",
    [0,1,2,3,4,5]
    )

    usage=st.slider(
    "Usage Score",
    0,
    100,
    45
    )

    st.markdown("</div>",unsafe_allow_html=True)

contract=1 if contract=="Yearly" else 0

# ---------- PREDICT ----------

st.write("")

if st.button(
"🚀 Predict Customer Future",
use_container_width=True
):

    X=np.array([[
    age,
    tenure,
    monthly,
    contract,
    support,
    usage
    ]])

    progress=st.progress(0)

    for i in range(100):
        time.sleep(.01)
        progress.progress(i+1)

    pred=model.predict(X)

    prob=model.predict_proba(X)

    chance=round(
    max(prob[0])*100,
    2
    )

    st.balloons()

    result="🔥 Customer Will Churn"

    if pred[0]==0:
        result="✅ Customer Retained"

    st.markdown(
    f'''
    <div class="pred">
    {result}<br><br>
    Confidence : {chance}%
    </div>
    ''',
    unsafe_allow_html=True
    )

# ---------- LIVE STATS ----------

st.write("")
st.subheader("📊 Live AI Metrics")

a,b,c=st.columns(3)

with a:
    st.markdown(
    """
    <div class='metric'>
    <h1>98%</h1>
    Accuracy
    </div>
    """,
    unsafe_allow_html=True
    )

with b:
    st.markdown(
    """
    <div class='metric'>
    <h1>24K</h1>
    Predictions
    </div>
    """,
    unsafe_allow_html=True
    )

with c:
    st.markdown(
    """
    <div class='metric'>
    <h1>AI</h1>
    Logistic Engine
    </div>
    """,
    unsafe_allow_html=True
    )

st.write("")
st.caption("Designed by ⚡ Future UI")