import pickle
import re
import string
import os
import numpy as np
from langdetect import detect, DetectorFactory
from collections import Counter

# Setting seed for consistent language detection
DetectorFactory.seed = 0

# Base path for model files
MODEL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGINAL_MODEL_PATH = os.path.join(MODEL_DIR, 'model', 'model.pkl')
ORIGINAL_VECTORIZER_PATH = os.path.join(MODEL_DIR, 'model', 'vectorizer.pkl')

def clean_text(text):
    text = text.encode('ascii', 'ignore').decode('ascii')
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(f'[{re.escape(string.punctuation)}]', ' ', text)
    # Match the original training cleaner more closely
    text = re.sub(r'\w*\d\w*', '', text) 
    text = re.sub(r'\s+', ' ', text).strip()
    return text

cached_original_model = None
cached_original_vectorizer = None

def load_original_model():
    global cached_original_model, cached_original_vectorizer
    if cached_original_model is None or cached_original_vectorizer is None:
        if not os.path.exists(ORIGINAL_MODEL_PATH) or not os.path.exists(ORIGINAL_VECTORIZER_PATH):
            raise FileNotFoundError("Original model files not found.")
        
        with open(ORIGINAL_MODEL_PATH, 'rb') as f:
            cached_original_model = pickle.load(f)
        with open(ORIGINAL_VECTORIZER_PATH, 'rb') as f:
            cached_original_vectorizer = pickle.load(f)
    return cached_original_model, cached_original_vectorizer

def analyze_text_patterns(text):
    text_lower = text.lower()
    
    satire_indicators = ['the onion', 'babylon bee', 'parody', 'satire', 'fictional', 'satirical']
    opinion_indicators = ['i believe', 'in my opinion', 'editorial', 'opinion piece', 'we think', 'my view', 'i reckon', 'commentary']
    
    # Expanded Factual/Real Indicators
    real_indicators = [
        'reported', 'according to', 'spokesperson', 'officials said', 
        'study finds', 'confirmed by', 'announced today', 'statement released',
        'press conference', 'department', 'federal', 'congress', 'senate',
        'white house', 'supreme court', 'minister', 'official source',
        'investigation', 'legislation', 'council', 'governor', 'representative',
        'economy', 'inflation', 'reserve', 'market', 'journalists', 'press'
    ]
    
    # Expanded Clickbait/Fake Indicators
    fake_indicators = [
        'miracle', 'shocking', 'conspiracy', 'exclusive photos', 'secret exposed', 
        'breakthrough cure', 'doctors hate', 'you won\'t believe', 'inside scoop',
        'alien', 'ufo', 'haarp', 'illuminati', 'deep state', 'hidden truth',
        'magic', 'cure-all', 'instant results', 'one weird trick'
    ]
    
    is_satire = any(indicator in text_lower for indicator in satire_indicators)
    is_opinion = any(indicator in text_lower for indicator in opinion_indicators)
    
    # Word boundaries for better matching
    real_score = 0
    for ind in real_indicators:
        if re.search(r'\b' + re.escape(ind) + r'\b', text_lower):
            real_score += 1
            
    fake_score = 0
    for ind in fake_indicators:
        if re.search(r'\b' + re.escape(ind) + r'\b', text_lower):
            fake_score += 1
    
    has_repeated_punct = bool(re.search(r'!!|\?\?|\.\.\.', text))
    
    words = text.split()
    caps_count = sum(1 for w in words if w.isupper() and len(w) > 1)
    caps_ratio = caps_count / len(words) if words else 0

    return {
        'is_satire': is_satire,
        'is_opinion': is_opinion,
        'real_score': real_score,
        'fake_score': fake_score,
        'has_repeated_punct': has_repeated_punct,
        'caps_ratio': caps_ratio,
        'word_count': len(words)
    }

def predict_news(text_input: str) -> dict:
    if len(text_input) > 20000:
        text_input = text_input[:20000]

    url_pattern = r'^https?://\S+$'
    if re.match(url_pattern, text_input.strip()):
        return {"status": "invalid", "message": "Please paste article text instead of only a URL."}

    words = text_input.split()
    if len(words) < 5:
        return {"status": "invalid", "message": "Please enter a longer news article (minimum 5 words)."}

    word_counts = Counter(words)
    if word_counts:
        most_common_word, count = word_counts.most_common(1)[0]
        if count / len(words) > 0.4:
            return {"status": "invalid", "message": "Text contains excessive repetition."}

    try:
        lang = detect(text_input)
        if lang != 'en':
            return {"status": "unsupported", "message": "Currently only English news articles are supported."}
    except:
        pass 

    patterns = analyze_text_patterns(text_input)
    reasons = []
    
    try:
        model, vectorizer = load_original_model()
        cleaned = clean_text(text_input)
        vectorized = vectorizer.transform([cleaned])
        
        ml_probs = model.predict_proba(vectorized)[0] if hasattr(model, "predict_proba") else [0.5, 0.5]
        ml_fake_prob = ml_probs[0]
        ml_real_prob = ml_probs[1]
    except Exception:
        ml_real_prob = 0.5
        ml_fake_prob = 0.5
        reasons.append("Intelligence engine fallback mode")

    # Correction logic
    rule_diff = patterns['real_score'] - patterns['fake_score']
    final_real_prob = ml_real_prob
    
    # Bias Correction: If ML is extremely biased toward Fake but we see 2+ Real indicators
    if ml_real_prob < 0.4 and rule_diff >= 2:
        # Boost to Real/Suspicious
        final_real_prob = 0.6 + (rule_diff * 0.05)
        reasons.append("Analysis found strong factual indicators despite linguistic style")
    
    # Counter-Clickbait Correction
    elif ml_real_prob > 0.6 and (patterns['fake_score'] >= 1 or patterns['caps_ratio'] > 0.25):
        final_real_prob = 0.45 - (patterns['fake_score'] * 0.1)
        reasons.append("Sensationalist markers detected in factual-looking text")

    if patterns['is_satire']:
        label = "Satire / Parody"
        reasons.append("Identified as satire/parody source")
        confidence = 0.99
    elif patterns['is_opinion']:
        label = "Opinion / Analysis"
        reasons.append("Language indicates personal opinion or editorial")
        confidence = 0.99
    else:
        if final_real_prob > 0.65:
            label = "Real"
        elif final_real_prob < 0.35:
            label = "Fake"
        else:
            label = "Suspicious"
            reasons.append("Analysis shows mixed signals between factual and biased reporting")
        
        confidence = final_real_prob if final_real_prob > 0.5 else (1 - final_real_prob)

    if label == "Real":
        if "factual indicators" not in "".join(reasons):
            reasons.append("Presence of formal news structures detected")
    elif label == "Fake":
        if "Sensationalist" not in "".join(reasons):
            reasons.append("Suspicious or unverified reporting patterns")
            
    if patterns['has_repeated_punct']:
        reasons.append("Excessive punctuation characteristic of clickbait")

    return {
        "status": "success",
        "data": {
            "label": label,
            "confidence": round(float(confidence), 2),
            "reasons": reasons[:3],
            "analysis": {
                "language": "English",
                "word_count": patterns['word_count'],
                "repetition_detected": False
            }
        }
    }
