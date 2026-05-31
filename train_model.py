import pandas as pd
import re
import nltk
import joblib

from nltk.corpus import stopwords

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

nltk.download("stopwords")

print("Loading dataset...")

df = pd.read_csv("data/customer_support_tickets.csv")

# -------------------------
# TEXT CREATION
# -------------------------

df["text"] = (
    df["Ticket Subject"].astype(str)
    + " "
    + df["Ticket Description"].astype(str)
)

# -------------------------
# TEXT CLEANING
# -------------------------

stop_words = set(stopwords.words("english"))

def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-zA-Z\s]", "", text)

    words = text.split()

    words = [
        word
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)

df["clean_text"] = df["text"].apply(clean_text)

# -------------------------
# TF-IDF
# -------------------------

vectorizer = TfidfVectorizer(max_features=5000)

X = vectorizer.fit_transform(df["clean_text"])

# ====================================================
# CATEGORY PREDICTION
# ====================================================

print("\nCATEGORY MODEL\n")

y_category = df["Ticket Type"]

X_train_cat, X_test_cat, y_train_cat, y_test_cat = train_test_split(
    X,
    y_category,
    test_size=0.2,
    random_state=42
)

category_model = LogisticRegression(max_iter=1000)

category_model.fit(X_train_cat, y_train_cat)

category_predictions = category_model.predict(X_test_cat)

print("Category Accuracy:")
print(accuracy_score(y_test_cat, category_predictions))

print("\nCategory Report:")
print(classification_report(
    y_test_cat,
    category_predictions
))

print("\nCategory Confusion Matrix:")
print(confusion_matrix(
    y_test_cat,
    category_predictions
))

# ====================================================
# PRIORITY PREDICTION
# ====================================================

print("\nPRIORITY MODEL\n")

y_priority = df["Ticket Priority"]

X_train_pri, X_test_pri, y_train_pri, y_test_pri = train_test_split(
    X,
    y_priority,
    test_size=0.2,
    random_state=42
)

priority_model = LogisticRegression(max_iter=1000)

priority_model.fit(X_train_pri, y_train_pri)

priority_predictions = priority_model.predict(X_test_pri)

print("Priority Accuracy:")
print(accuracy_score(
    y_test_pri,
    priority_predictions
))

print("\nPriority Report:")
print(classification_report(
    y_test_pri,
    priority_predictions
))

print("\nPriority Confusion Matrix:")
print(confusion_matrix(
    y_test_pri,
    priority_predictions
))

# ====================================================
# SAVE MODELS
# ====================================================

joblib.dump(
    category_model,
    "models/category_model.pkl"
)

joblib.dump(
    priority_model,
    "models/priority_model.pkl"
)

joblib.dump(
    vectorizer,
    "models/vectorizer.pkl"
)

print("\nModels Saved Successfully!")