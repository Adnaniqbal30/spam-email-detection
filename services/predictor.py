def predict_spam(text, model, vectorizer):
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    return "Spam" if pred == 1 else "Ham"

def predict_message_type(text, model, vectorizer):
    vec = vectorizer.transform([text])
    return model.predict(vec)[0]
