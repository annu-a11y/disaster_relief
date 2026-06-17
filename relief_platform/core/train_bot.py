# core/train_bot.py
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

with open("core/intents.json", "r") as file:
    data = json.load(file)

X = [item["pattern"] for item in data["intents"]]
y = [item["tag"] for item in data["intents"]]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()
model.fit(X_vec, y)

# Save model and vectorizer
joblib.dump(model, "core/chatbot_model.pkl")
joblib.dump(vectorizer, "core/vectorizer.pkl")
