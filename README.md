# MultiLingual Sentiment Analysis

A Streamlit web application that performs sentiment analysis on text in multiple languages (Hindi, Marathi, and English).

## Features

- Automatic language detection
- Translation from Hindi/Marathi to English
- Sentiment analysis using VADER sentiment analyzer
- Simple web interface built with Streamlit

## Requirements

```
streamlit
deep-translator
vaderSentiment
langdetect
```

## Installation

1. Install required packages:
```bash
pip install streamlit deep-translator vaderSentiment langdetect
```

## Usage

1. Run the application:
```bash
streamlit run main.py
```

2. Enter text in Hindi, Marathi, or English
3. View the translation (if applicable) and sentiment analysis result

## How it works

- Detects the language of input text
- Translates Hindi/Marathi text to English using Google Translator
- Analyzes sentiment using VADER (positive, negative, or neutral)
- Displays results in the web interface