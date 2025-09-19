# 🕵️‍♂️ Fake Job Posting Detector

> An AI-powered Streamlit app that helps detect fraudulent job postings based on text analysis.  
> Built using scikit-learn, TF-IDF vectorizer, and Logistic Regression. Trained on a real-world dataset from Kaggle.

---

## 🔍 About the Project

With job scams on the rise, this project offers a simple way to validate job postings before applying. Paste any job description and the app predicts whether it's **real** or **potentially fake**, with a confidence score.

---

## 💡 Features

- ✅ Paste job text to check for fraud
- ✅ Confidence score returned (0.00 to 1.00)
- ✅ Model trained on thousands of real & fake job postings
- ✅ Fully browser-based, no installation required
- ✅ Lightweight and fast (Logistic Regression)

---

## 🧠 Tech Stack

- [Streamlit](https://streamlit.io/) – Interactive frontend
- [Scikit-learn](https://scikit-learn.org/) – ML model + TF-IDF
- [Joblib](https://joblib.readthedocs.io/) – Model persistence
- [Pandas, NumPy] – Data manipulation

---

## 📦 Installation (Local)

```bash
# Create and activate environment
uv venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Install dependencies
uv pip install -r requirements.txt

# Run the app
streamlit run app.py
