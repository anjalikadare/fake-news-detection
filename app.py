import streamlit as st
import pickle
import re

st.set_page_config(page_title="Fake News Detector", layout="centered")

st.title("📰 Fake News Detection System")
st.write("Paste a news article below to check whether it is **Fake** or **Real**.")

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

news_text = st.text_area("Enter News Text", height=200)

if st.button("Analyze"):
    cleaned = clean_text(news_text)
    vector = tfidf.transform([cleaned])
    prediction = model.predict(vector)[0]
    confidence = model.predict_proba(vector).max()

    if prediction == 0:
        st.error(f"🚨 Fake News (Confidence: {confidence:.2f})")
    else:
        st.success(f"✅ Real News (Confidence: {confidence:.2f})")
