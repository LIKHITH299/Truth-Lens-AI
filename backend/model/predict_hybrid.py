import pickle
import re
import string
import os
import numpy as np

# Base path for model files
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
ORIGINAL_MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')
ORIGINAL_VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')

def clean_text(text):
    text = text.lower()
    text = re.sub(f'[{re.escape(string.punctuation)}]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

cached_original_model = None
cached_original_vectorizer = None

def load_original_model():
    global cached_original_model, cached_original_vectorizer
    if cached_original_model is None or cached_original_vectorizer is None:
        if not os.path.exists(ORIGINAL_MODEL_PATH) or not os.path.exists(ORIGINAL_VECTORIZER_PATH):
            raise FileNotFoundError("Original model files not found. Please run train.py first.")
        
        with open(ORIGINAL_MODEL_PATH, 'rb') as f:
            cached_original_model = pickle.load(f)
        with open(ORIGINAL_VECTORIZER_PATH, 'rb') as f:
            cached_original_vectorizer = pickle.load(f)
    return cached_original_model, cached_original_vectorizer

def analyze_text_patterns(text):
    """
    Analyze text for patterns that indicate real vs fake news
    """
    text_lower = text.lower()
    
    # Indicators of REAL news
    real_indicators = [
        'federal reserve', 'congress', 'senate', 'house of representatives',
        'supreme court', 'white house', 'president', 'governor',
        'university', 'research', 'study', 'scientists', 'researchers',
        'reported', 'according to', 'officials said', 'announced',
        'department of', 'federal', 'state', 'local government',
        'election', 'vote', 'ballot', 'campaign', 'approved',
        'infrastructure', 'budget', 'funding', 'investment',
        'stock market', 'economy', 'inflation', 'unemployment',
        'company', 'corporation', 'ceo', 'executive', 'board'
    ]
    
    # Indicators of FAKE news
    fake_indicators = [
        'miracle', 'breakthrough cure', 'secret', 'conspiracy',
        'cover up', 'they dont want you to know', 'doctors hate',
        'one weird trick', 'shocking', 'unbelievable', 'incredible',
        'alien', 'ufo', 'time travel', 'ancient civilization',
        'click here', 'exclusive photos', 'leaked', 'scandal',
        'overnight', 'instant', 'guaranteed', '100%', 'never before',
        'big pharma', 'mainstream media', 'deep state', 'false flag',
        'chemtrails', 'haarp', 'illuminati', 'new world order'
    ]
    
    real_score = sum(1 for indicator in real_indicators if indicator in text_lower)
    fake_score = sum(1 for indicator in fake_indicators if indicator in text_lower)
    
    # Check for sensational language
    sensational_words = ['!', 'shocking', 'unbelievable', 'incredible', 'amazing', 'miracle']
    sensational_count = sum(1 for word in sensational_words if word in text_lower)
    
    # Check for formal language patterns
    formal_patterns = ['according to', 'reports say', 'officials', 'spokesperson', 'statement']
    formal_count = sum(1 for pattern in formal_patterns if pattern in text_lower)
    
    # Check for numbers and statistics (more common in real news)
    number_pattern = r'\d+(?:\.\d+)?%|\$\d+(?:,\d{3})*(?:\.\d+)?|\d+(?:,\d{3})*'
    numbers = len(re.findall(number_pattern, text))
    
    return {
        'real_score': real_score,
        'fake_score': fake_score,
        'sensational_count': sensational_count,
        'formal_count': formal_count,
        'numbers_count': numbers,
        'text_length': len(text.split())
    }

def predict_news_hybrid(text):
    """
    Hybrid prediction combining ML model with rule-based analysis
    """
    try:
        model, vectorizer = load_original_model()
        cleaned_text = clean_text(text)
        vectorized_text = vectorizer.transform([cleaned_text])
        
        # Get ML prediction
        ml_prediction_code = model.predict(vectorized_text)[0]
        ml_prediction = "Real" if ml_prediction_code == 1 else "Fake"
        
        if hasattr(model, "predict_proba"):
            ml_probabilities = model.predict_proba(vectorized_text)[0]
            ml_confidence = float(np.max(ml_probabilities))
        else:
            ml_confidence = 1.0
            
    except Exception as e:
        print(f"ML model error: {e}")
        ml_prediction = "Fake"
        ml_confidence = 0.5
    
    # Get rule-based analysis
    patterns = analyze_text_patterns(text)
    
    # Calculate rule-based prediction
    rule_score = (patterns['real_score'] * 2 + patterns['formal_count'] + 
                  patterns['numbers_count'] * 0.5) - \
                 (patterns['fake_score'] * 2 + patterns['sensational_count'])
    
    if rule_score > 1:
        rule_prediction = "Real"
        rule_confidence = min(0.8, 0.5 + rule_score * 0.1)
    elif rule_score < -1:
        rule_prediction = "Fake"
        rule_confidence = min(0.8, 0.5 + abs(rule_score) * 0.1)
    else:
        rule_prediction = "Fake"  # Default to fake for uncertain cases
        rule_confidence = 0.6
    
    # Combine predictions
    if ml_prediction == rule_prediction:
        # Both agree - use higher confidence
        final_prediction = ml_prediction
        final_confidence = max(ml_confidence, rule_confidence)
        
        # Cap confidence to avoid overconfidence
        if final_confidence > 0.95:
            final_confidence = 0.95
        elif final_confidence > 0.90:
            final_confidence = 0.90
            
    else:
        # Disagree - use rule-based with moderate confidence
        final_prediction = rule_prediction
        final_confidence = max(0.6, min(ml_confidence, rule_confidence))
    
    # Special case: very short text gets lower confidence
    if patterns['text_length'] < 10:
        final_confidence = min(final_confidence, 0.7)
    
    return final_prediction, final_confidence

if __name__ == "__main__":
    # Test the hybrid model
    test_texts = [
        "Federal Reserve raises interest rates by 0.25% to combat inflation",
        "Scientists discover breakthrough cure for cancer using natural ingredients",
        "Congress passes bipartisan infrastructure bill with $1.2 trillion investment",
        "Miracle weight loss pill melts fat overnight while you sleep",
        "Local school district receives grant for STEM education programs",
        "Celebrity dies in shocking accident - click here for exclusive photos"
    ]
    
    print("=== HYBRID MODEL PREDICTIONS ===")
    for i, text in enumerate(test_texts, 1):
        pred, conf = predict_news_hybrid(text)
        patterns = analyze_text_patterns(text)
        
        print(f"\n{i}. Text: {text[:60]}...")
        print(f"   Prediction: {pred}, Confidence: {conf:.4f}")
        print(f"   Real indicators: {patterns['real_score']}, Fake indicators: {patterns['fake_score']}")
        print(f"   Formal: {patterns['formal_count']}, Sensational: {patterns['sensational_count']}")
        print(f"   Numbers: {patterns['numbers_count']}")
