import json
import joblib

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

with open("data/examples.json") as f:
    data = json.load(f)

texts = [x["text"] for x in data]
labels = [x["intent"] for x in data]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(texts)

model = MultinomialNB()

model.fit(X, labels)

joblib.dump(
    (model, vectorizer),
    "model/intent_model.pkl"
)

print("Model Trained")