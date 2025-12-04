import streamlit as st
from deep_translator import GoogleTranslator
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from langdetect import detect
import time

# Initialize VADER Sentiment Analyzer
sia = SentimentIntensityAnalyzer()

# Function to translate Hindi to English with retry mechanism
def translate_to_english(text, retries=3):
    for attempt in range(retries):
        try:
            translation = GoogleTranslator(source='auto', target='en').translate(text)
            return translation
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(1)  # Wait for 1 second before retrying
            else:
                return str(e)

# Function to detect language using langdetect
def detect_language(text):
    try:
        lang = detect(text)
        return lang
    except Exception as e:
        return str(e)

# Function to extract sentiment score
def extract_score(text):
    score = sia.polarity_scores(text)
    compound = score['compound']
    sentiment = 'neutral'
    if compound >= 0.05:
        sentiment = "positive"
    elif compound <= -0.05:
        sentiment = "negative"
    return sentiment

# Streamlit app
st.title('MultiLingual Sentiment Analysis')

text = st.text_input('Enter text:')
if text:
    detected_language = detect_language(text)
    
    if detected_language == 'hi':
        translation = translate_to_english(text)
        st.write("Translated text Hindi to English :", translation)
    elif detected_language == 'mr':
        translation = translate_to_english(text)
        st.write("Translated text Marathi to English :", translation)
    else:
        translation = text
        st.write("Text is already in English.")
    
    # Extract sentiment of the provided (or translated) text
    sentiment = extract_score(translation)
    st.write("Sentiment:", sentiment)
