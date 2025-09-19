import streamlit as st
import joblib
from utils import preprocess_text

# Load model and vectorizer
model = joblib.load("model/classifier.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

st.title("🕵️‍♂️ Fake Job Posting Detector")
st.markdown("Paste a job description and we'll detect if it's **real or fake**.")

job_text = st.text_area("Enter the job post:", height=300)

if st.button("Check Legitimacy"):
    if not job_text.strip():
        st.warning("Please paste a job description.")
    else:
        clean_text = preprocess_text(job_text)
        X = vectorizer.transform([clean_text])
        prediction = model.predict(X)[0]
        prob = model.predict_proba(X).max()

        if prediction == 1:
            st.error(f"🚨 This job posting **might be fake**. (Confidence: {prob:.2f})")
        else:
            st.success(f"✅ This job posting appears **genuine**. (Confidence: {prob:.2f})")
