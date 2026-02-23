import pandas as pd
import numpy as np
import re
import string
import pickle
import os
import sys

# Internal logging for debugging
with open('train_debug_internal.log', 'w') as f:
    f.write("Script started\n")
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score

def clean_text(text):
    text = text.lower()
    text = re.sub(f'[{re.escape(string.punctuation)}]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

def train_model():
    print("Loading data...")
    fake_df = pd.read_csv('backend/model/data/Fake.csv')
    true_df = pd.read_csv('backend/model/data/True.csv')

    # Add labels
    fake_df['label'] = 0
    true_df['label'] = 1

    # Combine datasets
    df = pd.concat([fake_df, true_df], axis=0)
    
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)

    # Clean text
    print("Cleaning text...")
    df['text'] = df['text'].apply(clean_text)

    X = df['text']
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

    # TF-IDF Vectorization
    print("Vectorizing text...")
    vectorizer = TfidfVectorizer()
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    # Models to train
    models = {
        "Logistic Regression": LogisticRegression(),
        "Decision Tree": DecisionTreeClassifier(),
        "Random Forest": RandomForestClassifier(),
        "Gradient Boosting": GradientBoostingClassifier()
    }

    best_model = None
    best_accuracy = 0
    best_model_name = ""

    for name, model in models.items():
        print(f"Training {name}...")
        model.fit(X_train_tfidf, y_train)
        y_pred = model.predict(X_test_tfidf)
        acc = accuracy_score(y_test, y_pred)
        print(f"{name} Accuracy: {acc:.4f}")

        if acc > best_accuracy:
            best_accuracy = acc
            best_model = model
            best_model_name = name

    print(f"Best model: {best_model_name} with accuracy {best_accuracy:.4f}")

    # Save best model and vectorizer
    print("Saving model and vectorizer...")
    with open('backend/model/model.pkl', 'wb') as f:
        pickle.dump(best_model, f)
    with open('backend/model/vectorizer.pkl', 'wb') as f:
        pickle.dump(vectorizer, f)

    print("Pipeline complete.")

if __name__ == "__main__":
    train_model()
