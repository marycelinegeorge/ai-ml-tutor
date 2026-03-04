import streamlit as st
from ollama_ai_helper import get_explanation

st.set_page_config(page_title="AI ML Tutor", layout="centered")

st.title("🤖 AI Machine Learning Tutor")

topics = [
    "Linear Regression",
    "Logistic Regression",
    "Decision Trees",
    "Random Forest",
    "Gradient Descent",
    "Overfitting vs Underfitting"
]

selected_topic = st.selectbox("Select a Machine Learning Topic:", topics)

if st.button("Explain Topic"):
    with st.spinner("Generating explanation..."):
        explanation = get_explanation(selected_topic)
    st.write(explanation)