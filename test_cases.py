#!/usr/bin/env python3
"""
Test cases for Fake News Detection System
Tests both fake and real news examples
"""

import requests
import json

API_URL = "http://localhost:8000/predict"

def test_prediction(text, expected_type=None):
    """Test a single news text prediction"""
    try:
        response = requests.post(API_URL, json={"text": text})
        result = response.json()
        
        print(f"\n{'='*60}")
        print(f"Test Text: {text[:100]}{'...' if len(text) > 100 else ''}")
        print(f"Prediction: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.4f}")
        
        if expected_type:
            status = "✅" if result['prediction'] == expected_type else "❌"
            print(f"Expected: {expected_type} {status}")
        
        return result
        
    except Exception as e:
        print(f"Error testing text: {e}")
        return None

def main():
    print("🔍 Fake News Detection System - Test Cases")
    print("=" * 60)
    
    # Test cases - FAKE NEWS examples
    fake_news_tests = [
        "Scientists discover breakthrough cure for cancer using natural ingredients that big pharma doesn't want you to know about",
        "Breaking: Alien spacecraft found in Area 51, government confirms existence of extraterrestrial life",
        "Celebrity dies in shocking accident - click here for exclusive photos and details",
        "Miracle weight loss pill melts fat overnight while you sleep - doctors hate this one weird trick",
        "President arrested in secret midnight raid, mainstream media covering up the truth",
        "Bitcoin will reach $1 million by next week according to anonymous insider source",
        "Ancient civilization discovered under Antarctica with advanced technology",
        "Chemtrails are real: government admits to weather control program"
    ]
    
    # Test cases - REAL NEWS examples (more realistic)
    real_news_tests = [
        "Federal Reserve raises interest rates by 0.25% to combat inflation",
        "Local elections scheduled for next month with record voter registration",
        "Scientists publish research on climate change impacts in Nature journal",
        "Stock market closes higher as tech companies report earnings",
        "New highway construction project approved by city council",
        "University announces breakthrough in renewable energy research",
        "Health officials recommend flu shots as winter season approaches",
        "Sports team wins championship in final match with overtime victory"
    ]
    
    print("\n📰 TESTING FAKE NEWS EXAMPLES")
    for i, text in enumerate(fake_news_tests, 1):
        print(f"\nTest {i}:")
        test_prediction(text, "Fake")
    
    print("\n📰 TESTING REAL NEWS EXAMPLES")
    for i, text in enumerate(real_news_tests, 1):
        print(f"\nTest {i}:")
        test_prediction(text, "Real")
    
    print("\n" + "="*60)
    print("✅ Testing Complete!")
    print("\n💡 Tips for interpreting results:")
    print("- High confidence (>0.95) indicates strong prediction")
    print("- Medium confidence (0.80-0.95) suggests uncertainty")
    print("- Low confidence (<0.80) may need manual review")
    print("- Always verify important news through multiple sources")

if __name__ == "__main__":
    main()
