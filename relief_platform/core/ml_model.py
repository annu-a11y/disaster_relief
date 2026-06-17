# core/ml_model.py
import joblib

model = joblib.load("core/chatbot_model.pkl")
vectorizer = joblib.load("core/vectorizer.pkl")
