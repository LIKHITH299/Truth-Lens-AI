import pickle
import re
import string
import os
import numpy as np

# Base path for model files
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
BALANCED_MODEL_PATH = os.path.join(MODEL_DIR, 'model_balanced.pkl')
BALANCED_VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer_balanced.pkl')

def clean_text(text):
    text = text.lower()
    text = re.sub(f'[{re.escape(string.punctuation)}]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

cached_balanced_model = None
cached_balanced_vectorizer = None

def load_balanced_model():
    global cached_balanced_model, cached_balanced_vectorizer
    if cached_balanced_model is None or cached_balanced_vectorizer is None:
        if not os.path.exists(BALANCED_MODEL_PATH) or not os.path.exists(BALANCED_VECTORIZER_PATH):
            raise FileNotFoundError("Balanced model files not found. Please run fix_model_bias.py first.")
        
        with open(BALANCED_MODEL_PATH, 'rb') as f:
            cached_balanced_model = pickle.load(f)
        with open(BALANCED_VECTORIZER_PATH, 'rb') as f:
            cached_balanced_vectorizer = pickle.load(f)
    return cached_balanced_model, cached_balanced_vectorizer

def predict_news_balanced(text):
    """
    Predict news using balanced model with better calibration
    """
    model, vectorizer = load_balanced_model()
    cleaned_text = clean_text(text)
    vectorized_text = vectorizer.transform([cleaned_text])
    
    prediction_code = model.predict(vectorized_text)[0]
    prediction = "Real" if prediction_code == 1 else "Fake"
    
    # Get confidence score
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(vectorized_text)[0]
        confidence = float(np.max(probabilities))
        
        # Apply calibration to reduce overconfidence
        if confidence > 0.95:
            confidence = 0.90 + (confidence - 0.95) * 0.2  # Scale down very high confidence
        elif confidence > 0.90:
            confidence = 0.85 + (confidence - 0.90) * 0.3
    else:
        confidence = 0.85  # Default moderate confidence
    
    return prediction, confidence

def predict_news_ensemble(text):
    """
    Use ensemble of original and balanced models for more balanced predictions
    """
    try:
        # Try to import original predict function
        from .predict import predict_news as original_predict
        original_pred, original_conf = original_predict(text)
    except:
        original_pred, original_conf = "Fake", 0.8
    
    balanced_pred, balanced_conf = predict_news_balanced(text)
    
    # If both agree, use that prediction with higher confidence
    if original_pred == balanced_pred:
        confidence = max(original_conf, balanced_conf)
        return original_pred, confidence
    else:
        # If they disagree, use balanced model with moderate confidence
        return balanced_pred, min(balanced_conf, 0.85)

if __name__ == "__main__":
    # Quick test
    try:
        test_texts = [
            "Federal Reserve raises interest rates by 0.25% to combat inflation",
            "Scientists discover breakthrough cure for cancer using natural ingredients",
            "Congress passes bipartisan infrastructure bill with $1.2 trillion investment",
            "Miracle weight loss pill melts fat overnight while you sleep"
        ]
        
        print("=== BALANCED MODEL PREDICTIONS ===")
        for text in test_texts:
            pred, conf = predict_news_balanced(text)
            print(f"Text: {text[:50]}...")
            print(f"Prediction: {pred}, Confidence: {conf:.4f}")
            print()
            
    except Exception as e:
        print(f"Error: {e}")
