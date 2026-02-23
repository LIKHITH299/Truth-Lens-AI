#!/usr/bin/env python3
"""
Integration Test Script for Fake News Detection System
Tests both existing manual prediction and new real-time news verification
"""

import requests
import json
from datetime import datetime

API_BASE = "http://localhost:8000"

def test_manual_prediction():
    """Test existing manual prediction endpoint"""
    print("🔍 Testing Manual Prediction (POST /predict)")
    print("=" * 50)
    
    test_text = "Federal Reserve raises interest rates by 0.25% to combat inflation"
    
    try:
        response = requests.post(f"{API_BASE}/predict", json={"text": test_text})
        result = response.json()
        
        print(f"Input: {test_text}")
        print(f"Prediction: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.4f}")
        print("✅ Manual prediction working correctly")
        return True
        
    except Exception as e:
        print(f"❌ Manual prediction failed: {e}")
        return False

def test_live_news_verification():
    """Test new real-time news verification endpoint"""
    print("\n🌍 Testing Live News Verification (GET /verify-live-news)")
    print("=" * 60)
    
    try:
        response = requests.get(f"{API_BASE}/verify-live-news")
        results = response.json()
        
        print(f"Fetched and processed {len(results)} live news articles")
        print("\nSample results:")
        
        # Show first 3 results
        for i, article in enumerate(results[:3], 1):
            print(f"\n{i}. News: {article['news'][:80]}...")
            print(f"   Prediction: {article['prediction']}")
            print(f"   Confidence: {article['confidence']:.4f}")
        
        print(f"\n✅ Live news verification working correctly")
        print(f"📊 Total articles processed: {len(results)}")
        return True
        
    except Exception as e:
        print(f"❌ Live news verification failed: {e}")
        return False

def test_api_health():
    """Test API health endpoint"""
    print("\n🏥 Testing API Health")
    print("=" * 30)
    
    try:
        response = requests.get(f"{API_BASE}/")
        result = response.json()
        print(f"Status: {result['message']}")
        print("✅ API is healthy")
        return True
        
    except Exception as e:
        print(f"❌ API health check failed: {e}")
        return False

def main():
    """Run all integration tests"""
    print("🧪 Fake News Detection System - Integration Tests")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Run all tests
    tests = [
        ("API Health", test_api_health),
        ("Manual Prediction", test_manual_prediction),
        ("Live News Verification", test_live_news_verification)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🚀 Running {test_name} Test...")
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print("\n" + "=" * 60)
    print("📋 TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All tests passed! Integration successful.")
    else:
        print("⚠️  Some tests failed. Check the logs above.")
    
    print("\n💡 Usage Examples:")
    print("1. Manual prediction: POST http://localhost:8000/predict")
    print("2. Live news verification: GET http://localhost:8000/verify-live-news")
    print("3. API health: GET http://localhost:8000/")

if __name__ == "__main__":
    main()
