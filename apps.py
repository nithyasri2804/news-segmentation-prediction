{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "de987aab-3d5a-4f45-b879-a68543e45c32",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st\n",
    "import joblib\n",
    "import re\n",
    "fake_model = joblib.load(\"fake_news_model.pkl\")\n",
    "sentiment_model = joblib.load(\"sentiment_model.pkl\")\n",
    "def clean_text(text):\n",
    "    text = str(text).lower()\n",
    "    text = re.sub(r'http\\S+|www\\S+', '', text)\n",
    "    text = re.sub(r'[^a-zA-Z\\s]', '', text)\n",
    "    text = re.sub(r'\\s+', ' ', text)\n",
    "    return text.strip()\n",
    "st.set_page_config(\n",
    "    page_title=\"News Detection System\",\n",
    "    page_icon=\"📰\"\n",
    ")\n",
    "st.title(\"📰 Intelligent News Analysis System\")\n",
    "st.write(\"Fake News Detection and Sentiment Analysis\")\n",
    "news = st.text_area(\"Enter News Article\")\n",
    "if st.button(\"Analyze News\"):\n",
    "    if news.strip():\n",
    "        cleaned = clean_text(news)\n",
    "        fake = fake_model.predict([cleaned])[0]\n",
    "        sentiment = sentiment_model.predict([cleaned])[0]\n",
    "        st.subheader(\"Analysis Results\")\n",
    "        st.write(\"News Classification:\", fake.upper())\n",
    "        st.write(\"News Sentiment:\", sentiment.upper())\n",
    "    else:\n",
    "        st.warning(\"Please enter a news article.\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
