import streamlit as st
import joblib
import time
import re

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"(.)\1{2,}", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

st.set_page_config(page_title="Super30 Sentiment Analyzer", layout="wide")

st.markdown(
    """
    <div style='text-align:center; padding:20px; background:linear-gradient(90deg,#6a11cb,#2575fc); border-radius:15px;'>
        <h1 style='color:white;'>🤖 Super30 — AI Sentiment Analyzer</h1>
        <p style='color:white; font-size:18px;'>Analyze ChatGPT Reviews using NLP & Machine Learning 🚀</p>
    </div>
    """,
    unsafe_allow_html=True
)

model = joblib.load("models/sentiment_model.joblib")

review = st.text_area("🗣 Enter a ChatGPT Review", height=150, placeholder="Type your honest feedback about ChatGPT here...")

if st.button("🔍 Analyze Sentiment"):
    if review.strip():
        with st.spinner("Analyzing sentiment... Please wait ⏳"):
            time.sleep(1)
            cleaned = clean_text(review)
            pred = model.predict([cleaned])[0]
            prob = model.predict_proba([cleaned]).max()

        st.markdown("<hr>", unsafe_allow_html=True)
        if pred.lower() == "positive":
            st.markdown(
                f"""
                <div style='text-align:center; background:linear-gradient(135deg,#00b09b,#96c93d); padding:30px; border-radius:15px; color:white;'>
                    <h2>😊 Positive Sentiment Detected!</h2>
                    <p style='font-size:18px;'>Confidence Score: {prob:.2f}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        elif pred.lower() == "negative":
            st.markdown(
                f"""
                <div style='text-align:center; background:linear-gradient(135deg,#ff4b1f,#ff9068); padding:30px; border-radius:15px; color:white;'>
                    <h2>😞 Negative Sentiment Detected!</h2>
                    <p style='font-size:18px;'>Confidence Score: {prob:.2f}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div style='text-align:center; background:linear-gradient(135deg,#667db6,#0082c8,#0082c8,#667db6); padding:30px; border-radius:15px; color:white;'>
                    <h2>😐 Neutral Sentiment Detected!</h2>
                    <p style='font-size:18px;'>Confidence Score: {prob:.2f}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<hr>", unsafe_allow_html=True)
    else:
        st.warning("⚠️ Please enter a review to analyze.")

st.caption("Built with ❤️ using Scikit-learn & Streamlit | Designed by Rochit")
