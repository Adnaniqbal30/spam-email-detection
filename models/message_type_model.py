import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

def train_message_type_model(data_path):
    df = pd.read_csv(data_path, on_bad_lines='skip')
    df.dropna(subset=['text', 'label'], inplace=True)

    X = df['text'].astype(str)
    y = df['label'].astype(str).str.lower()

    vectorizer = TfidfVectorizer()
    X_vec = vectorizer.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42
    )

    model = MultinomialNB()
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))

    return model, vectorizer, accuracy
