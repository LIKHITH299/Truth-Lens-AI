import pandas as pd
import numpy as np
import re
import string
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.utils import class_weight

def clean_text(text):
    text = text.lower()
    text = re.sub(f'[{re.escape(string.punctuation)}]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

def train_balanced_model():
    print("Loading data...")
    fake_df = pd.read_csv('backend/model/data/Fake.csv')
    true_df = pd.read_csv('backend/model/data/True.csv')

    # Add labels
    fake_df['label'] = 0  # Fake
    true_df['label'] = 1  # Real

    # Combine datasets
    df = pd.concat([fake_df, true_df], axis=0)
    
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)
    
    print(f"Dataset balance: {len(fake_df)} fake, {len(true_df)} real")
    print(f"Fake percentage: {len(fake_df)/(len(fake_df)+len(true_df))*100:.1f}%")
    print(f"Real percentage: {len(true_df)/(len(fake_df)+len(true_df))*100:.1f}%")

    # Clean text
    print("Cleaning text...")
    df['text'] = df['text'].apply(clean_text)

    X = df['text']
    y = df['label']

    # Split with stratification to maintain balance
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

    print(f"Training set balance: {sum(y_train==0)} fake, {sum(y_train==1)} real")
    print(f"Test set balance: {sum(y_test==0)} fake, {sum(y_test==1)} real")

    # TF-IDF Vectorization with better parameters
    print("Vectorizing text...")
    vectorizer = TfidfVectorizer(
        max_features=10000,
        ngram_range=(1, 2),
        stop_words='english',
        min_df=2,
        max_df=0.95
    )
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    # Models with balanced class weights
    models = {
        "Logistic Regression": LogisticRegression(
            class_weight='balanced',
            max_iter=1000,
            random_state=42
        ),
        "Decision Tree": DecisionTreeClassifier(
            class_weight='balanced',
            max_depth=10,
            min_samples_split=5,
            random_state=42
        ),
        "Random Forest": RandomForestClassifier(
            class_weight='balanced',
            n_estimators=100,
            max_depth=15,
            random_state=42
        ),
        "Gradient Boosting": GradientBoostingClassifier(
            n_estimators=100,
            max_depth=6,
            random_state=42
        )
    }

    best_model = None
    best_accuracy = 0
    best_model_name = ""
    best_report = None

    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train_tfidf, y_train)
        y_pred = model.predict(X_test_tfidf)
        acc = accuracy_score(y_test, y_pred)
        
        print(f"{name} Accuracy: {acc:.4f}")
        
        # Detailed classification report
        report = classification_report(y_test, y_pred, target_names=['Fake', 'Real'], output_dict=True)
        print(f"{name} Fake F1: {report['Fake']['f1-score']:.4f}")
        print(f"{name} Real F1: {report['Real']['f1-score']:.4f}")
        
        # Check if model is balanced (not just predicting one class)
        fake_pred_rate = sum(y_pred == 0) / len(y_pred)
        real_pred_rate = sum(y_pred == 1) / len(y_pred)
        print(f"{name} Prediction distribution - Fake: {fake_pred_rate:.2f}, Real: {real_pred_rate:.2f}")

        # Use balanced accuracy (average of both classes) instead of overall accuracy
        balanced_acc = (report['Fake']['f1-score'] + report['Real']['f1-score']) / 2
        
        if balanced_acc > best_accuracy and 0.2 < fake_pred_rate < 0.8:  # Ensure model isn't biased
            best_accuracy = balanced_acc
            best_model = model
            best_model_name = name
            best_report = report

    print(f"\nBest model: {best_model_name} with balanced accuracy {best_accuracy:.4f}")
    
    if best_report:
        print(f"Best model Fake F1: {best_report['Fake']['f1-score']:.4f}")
        print(f"Best model Real F1: {best_report['Real']['f1-score']:.4f}")

    # Save best model and vectorizer
    print("Saving balanced model and vectorizer...")
    with open('backend/model/model_balanced.pkl', 'wb') as f:
        pickle.dump(best_model, f)
    with open('backend/model/vectorizer_balanced.pkl', 'wb') as f:
        pickle.dump(vectorizer, f)

    print("Balanced training complete.")
    
    # Test with sample predictions
    print("\n=== SAMPLE PREDICTIONS ===")
    test_texts = [
        "Federal Reserve raises interest rates by 0.25% to combat inflation",
        "Scientists discover breakthrough cure for cancer using natural ingredients",
        "Congress passes bipartisan infrastructure bill with $1.2 trillion investment",
        "Miracle weight loss pill melts fat overnight while you sleep"
    ]
    
    for text in test_texts:
        cleaned = clean_text(text)
        vectorized = vectorizer.transform([cleaned])
        pred = best_model.predict(vectorized)[0]
        pred_label = "Real" if pred == 1 else "Fake"
        
        if hasattr(best_model, "predict_proba"):
            confidence = best_model.predict_proba(vectorized)[0].max()
        else:
            confidence = 1.0
            
        print(f"Text: {text[:50]}...")
        print(f"Prediction: {pred_label}, Confidence: {confidence:.4f}")
        print()

if __name__ == "__main__":
    train_balanced_model()
