import pandas as pd
import numpy as np
import streamlit as st
import re
import nltk
import pickle
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import Adam
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from tensorflow.keras.models import load_model



nltk.download("stopwords")
stopwords = set(nltk.corpus.stopwords.words("english"))

model = load_model("otp_model.h5")

with open("vectorize.pkl", "rb") as file:
    vectorize = pickle.load(file)



def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9 ]', '', text)
    text = " ".join([word for word in text.split() if word not in stopwords])
    return text


#  --------------------------
# STREAMLIT UI DESIGN
# --------------------------
st.set_page_config(page_title="OTP Spam Detection", page_icon="🔐", layout="centered")

st.title("🔐 OTP Spam vs Ham Detection")
st.write("Enter any OTP-related SMS text to check whether it is **Spam** or **Safe (Ham)**.")

user_input = st.text_area("✉️ Enter SMS Text:", height=150)


# Predict Button
if st.button("🔎 Predict"):

    if user_input.strip() == "":
        st.warning("Please enter a message before predicting.")
    else:
        # Clean & Transform
        cleaned = clean_text(user_input)
        vectorized = vectorize.transform([cleaned]).toarray()
        
        # Prediction
        prob = model.predict(vectorized)[0][0]
        label = "SPAM 🚨" if prob >= 0.5 else "HAM ✅"

        # Colored Result Box
        if label == "SPAM 🚨":
            st.error(f"**Prediction: {label}**")
            st.write(f"**Spam Probability:** `{prob:.4f}`")
        else:
            st.success(f"**Prediction: {label}**")
            st.write(f"**Ham Probability:** `{1 - prob:.4f}`")


st.markdown("---")
st.markdown("✅ *Developed by Ganesh — Deep Learning OTP Spam Detector*")
