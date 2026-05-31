import joblib

from utils.cleaner import clean_text

category_model = joblib.load(
    "models/category_model.pkl"
)

priority_model = joblib.load(
    "models/priority_model.pkl"
)

vectorizer = joblib.load(
    "models/vectorizer.pkl"
)

def predict_ticket(ticket_text):

    text = ticket_text.lower()

    # ==========================
    # RULE ENGINE
    # ==========================

    if any(word in text for word in [
        "internet",
        "wifi",
        "network",
        "connection",
        "server",
        "bug",
        "error",
        "technical"
    ]):
        return "Technical issue", "High"

    if any(word in text for word in [
        "refund",
        "money back",
        "return"
    ]):
        return "Refund request", "Medium"

    if any(word in text for word in [
        "payment",
        "billing",
        "invoice",
        "charged",
        "charge"
    ]):
        return "Billing inquiry", "Medium"

    if any(word in text for word in [
        "cancel",
        "cancellation",
        "terminate"
    ]):
        return "Cancellation request", "Low"

    if any(word in text for word in [
        "product",
        "feature",
        "recommendation"
    ]):
        return "Product inquiry", "Low"

    # ==========================
    # ML MODEL FALLBACK
    # ==========================

    cleaned = clean_text(ticket_text)

    vectorized = vectorizer.transform(
        [cleaned]
    )

    category = category_model.predict(
        vectorized
    )[0]

    priority = priority_model.predict(
        vectorized
    )[0]

    return category, priority