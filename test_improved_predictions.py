#!/usr/bin/env python3
"""
Test the improved hybrid predictions
"""

import requests
import json

API_URL = "http://localhost:8000/predict"

def test_prediction(text, expected=None):
    """Test a single prediction"""
    try:
        response = requests.post(API_URL, json={"text": text})
        result = response.json()
        
        print(f"Text: {text[:60]}...")
        print(f"Prediction: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.4f}")
        
        if expected:
            status = "✅" if result['prediction'] == expected else "❌"
            print(f"Expected: {expected} {status}")
        
        print()
        return result
        
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    print("🧪 Testing Improved Hybrid Predictions")
    print("=" * 50)
    
    test_cases = [
        # Should be REAL
        ("Federal Reserve raises interest rates by 0.25% to combat inflation", "Real"),
        ("Congress passes bipartisan infrastructure bill with $1.2 trillion investment", "Real"),
        ("Scientists publish research on climate change impacts in Nature journal", "Real"),
        ("Local school district receives grant for STEM education programs", "Real"),
        ("Stock market closes higher as tech companies report quarterly earnings", "Real"),
        
        # Should be FAKE
        ("Scientists discover breakthrough cure for cancer using natural ingredients", "Fake"),
        ("Miracle weight loss pill melts fat overnight while you sleep", "Fake"),
        ("Celebrity dies in shocking accident - click here for exclusive photos", "Fake"),
        ("Breaking: Alien spacecraft found in Area 51, government confirms existence", "Fake"),
        ("Bitcoin will reach $1 million by next week according to anonymous source", "Fake"),
    ]
    
    results = []
    for text, expected in test_cases:
        result = test_prediction(text, expected)
        if result:
            results.append((text, expected, result['prediction'], result['confidence']))
    
    # Summary
    print("=" * 50)
    print("📊 SUMMARY")
    print("=" * 50)
    
    correct = sum(1 for _, expected, predicted, _ in results if expected == predicted)
    total = len(results)
    
    print(f"Correct predictions: {correct}/{total} ({correct/total*100:.1f}%)")
    
    # Confidence analysis
    high_conf = sum(1 for _, _, _, conf in results if conf > 0.9)
    med_conf = sum(1 for _, _, _, conf in results if 0.7 <= conf <= 0.9)
    low_conf = sum(1 for _, _, _, conf in results if conf < 0.7)
    
    print(f"High confidence (>0.9): {high_conf}")
    print(f"Medium confidence (0.7-0.9): {med_conf}")
    print(f"Low confidence (<0.7): {low_conf}")
    
    # Check if we have both predictions
    predictions = [pred for _, _, pred, _ in results]
    has_real = "Real" in predictions
    has_fake = "Fake" in predictions
    
    print(f"\nPrediction diversity:")
    print(f"Real predictions: {predictions.count('Real')}")
    print(f"Fake predictions: {predictions.count('Fake')}")
    
    if has_real and has_fake:
        print("✅ Model is now making balanced predictions!")
    else:
        print("❌ Model still seems biased")

if __name__ == "__main__":
    main()
