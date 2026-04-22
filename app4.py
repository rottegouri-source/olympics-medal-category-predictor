import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("model4.pkl", "rb"))

# Page settings
st.set_page_config(
    page_title="Olympics Medal Category Predictor",
    page_icon="🏅",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #003366;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 18px;
    margin-bottom: 30px;
}

.box {
    padding: 20px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
}

.stButton>button {
    width: 100%;
    height: 3em;
    background: linear-gradient(to right, #FFD700, #FFA500);
    color: black;
    font-size: 20px;
    border-radius: 10px;
    font-weight: bold;
}

.result {
    text-align: center;
    font-size: 32px;
    font-weight: bold;
    color: green;
    padding: 15px;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🏅 Olympics Medal Category Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI Model predicts medal performance category</div>', unsafe_allow_html=True)

# Input Section
st.markdown('<div class="box">', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    gold = st.number_input("🥇 Gold Medals", min_value=0, step=1)

with col2:
    silver = st.number_input("🥈 Silver Medals", min_value=0, step=1)

with col3:
    bronze = st.number_input("🥉 Bronze Medals", min_value=0, step=1)

st.write("")

# Predict Button
if st.button("🔍 Predict Category"):
    result = model.predict([[gold, silver, bronze]])[0]

    emoji = "🏆"
    if result == "No Medal":
        emoji = "❌"
    elif result == "Low Medal":
        emoji = "🥉"
    elif result == "Medium Medal":
        emoji = "🥈"
    elif result == "High Medal":
        emoji = "🥇"

    st.markdown(
        f'<div class="result">{emoji} Predicted Category: {result}</div>',
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# Info Section
st.write("")
st.subheader("📌 Category Meaning")

data = {
    "Category": ["No Medal", "Low Medal", "Medium Medal", "High Medal"],
    "Range": ["0", "1 - 3", "4 - 10", "11+"]
}

st.table(pd.DataFrame(data))

# Footer
st.markdown('<div class="footer">Developed by Gouri Rotte | Walchand Institute of Technology</div>', unsafe_allow_html=True)