import pickle
import re
import string
import os
import numpy as np

# Base path for model files
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')
VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')

def clean_text(text):
    text = text.lower()
    text = re.sub(f'[{re.escape(string.punctuation)}]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

cached_model = None
cached_vectorizer = None

def load_model():
    global cached_model, cached_vectorizer
    if cached_model is None or cached_vectorizer is None:
        if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
            raise FileNotFoundError("Model or Vectorizer files not found. Please run train.py first.")
        
        with open(MODEL_PATH, 'rb') as f:
            cached_model = pickle.load(f)
        with open(VECTORIZER_PATH, 'rb') as f:
            cached_vectorizer = pickle.load(f)
    return cached_model, cached_vectorizer

def predict_news(text):
    model, vectorizer = load_model()
    cleaned_text = clean_text(text)
    vectorized_text = vectorizer.transform([cleaned_text])
    
    prediction_code = model.predict(vectorized_text)[0]
    prediction = "Real" if prediction_code == 1 else "Fake"
    
    # Get confidence score
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(vectorized_text)[0]
        confidence = float(np.max(probabilities))
    else:
        # Decision trees might not always have predict_proba depending on implementation/params
        confidence = 1.0 
    
    return prediction, confidence

if __name__ == "__main__":
    # Quick test if run directly
    try:
        res, conf = predict_news("This is a sample news text to test the model.")
        print(f"Prediction: {res}, Confidence: {conf}")
    except Exception as e:
        print(f"Error: {e}")
