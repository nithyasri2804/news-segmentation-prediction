import streamlit as st
import joblib
import re
fake_model = joblib.load("fake_news_model.pkl")
sentiment_model = joblib.load("sentiment_model.pkl")
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()
st.title("Intelligent News Sentiment Analysis")
st.subheader("Fake News Detection System")
news = st.text_area("Enter News Content")
if st.button("Predict"):
    if news.strip():
        cleaned_news = clean_text(news)

        fake_result = fake_model.predict([cleaned_news])
        sentiment_result = sentiment_model.predict([cleaned_news])

        st.success(f"News Prediction: {fake_result[0]}")
        st.info(f"Sentiment: {sentiment_result[0]}")

    else:
        st.warning("Please enter news content.")
