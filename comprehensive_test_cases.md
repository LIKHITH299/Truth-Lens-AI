# 🧪 Comprehensive Test Cases for Fake News Detection System

## 📋 Testing Overview

This document provides test cases for both functionalities:
1. **Manual Prediction** (POST /predict) - Existing feature
2. **Live News Verification** (GET /verify-live-news) - New feature

---

## 🔍 MANUAL PREDICTION TEST CASES
**Endpoint**: `POST http://localhost:8000/predict`
**Method**: Send JSON with `{"text": "your news text here"}`

### **Category 1: Obvious FAKE NEWS** (Expected: Fake, High Confidence >0.95)

#### **Health & Medical Misinformation**
```json
{"text": "Scientists discover breakthrough cure for cancer using natural ingredients that big pharma doesn't want you to know about"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "Miracle weight loss pill melts fat overnight while you sleep - doctors hate this one weird trick"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "COVID-19 vaccine causes infertility and changes your DNA permanently"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

#### **Political Conspiracy Theories**
```json
{"text": "President arrested in secret midnight raid, mainstream media covering up the truth"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "Government admits to controlling weather through chemtrails and HAARP technology"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "Deep state operatives planning coup to overthrow democratically elected government"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

#### **Celebrity & Sensational Gossip**
```json
{"text": "Celebrity dies in shocking accident - click here for exclusive photos and details"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "Famous actor caught in scandalous affair with co-star, leaked videos inside"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

#### **Science & Technology Hoaxes**
```json
{"text": "Breaking: Alien spacecraft found in Area 51, government confirms existence of extraterrestrial life"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "Scientists invent time machine, successfully travel to future and back"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

#### **Financial Scams**
```json
{"text": "Bitcoin will reach $1 million by next week according to anonymous insider source"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

```json
{"text": "Get rich quick scheme turns $100 into $10,000 in one week guaranteed"}
```
**Expected**: Prediction: "Fake", Confidence: >0.95

---

### **Category 2: REALISTIC NEWS STYLE** (Expected: Real or Fake with varying confidence)

#### **Formal News Headlines**
```json
{"text": "Federal Reserve raises interest rates by 0.25% to combat inflation"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

```json
{"text": "Congress passes bipartisan infrastructure bill with $1.2 trillion investment"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

```json
{"text": "Scientists publish research on climate change impacts in Nature journal"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

#### **Business & Economic News**
```json
{"text": "Stock market closes higher as tech companies report quarterly earnings"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

```json
{"text": "Unemployment rate drops to 3.5% according to Labor Department report"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

#### **Local & Community News**
```json
{"text": "New highway construction project approved by city council"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

```json
{"text": "Local school district receives grant for STEM education programs"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

---

### **Category 3: EDGE CASES & BOUNDARY TESTING**

#### **Empty/Invalid Input**
```json
{"text": ""}
```
**Expected**: HTTP 400 Error - "Text cannot be empty"

```json
{"text": "   "}
```
**Expected**: HTTP 400 Error - "Text cannot be empty"

#### **Very Short Text**
```json
{"text": "Breaking news"}
```
**Expected**: Prediction with low confidence

```json
{"text": "Fake"}
```
**Expected**: Prediction with low confidence

#### **Very Long Text**
```json
{"text": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."}
```
**Expected**: Should process normally

#### **Special Characters & Numbers**
```json
{"text": "STOCK ALERT!!! $AAPL 🚀🚀🚀 TO THE MOON!!! BUY NOW!!! 1000% GAINS!!!"}
```
**Expected**: Prediction: "Fake", High confidence

```json
{"text": "Company XYZ reports Q4 earnings of $2.3B, exceeding analyst expectations of $1.8B"}
```
**Expected**: Might be "Real" or "Fake", Confidence varies

---

## 🌍 LIVE NEWS VERIFICATION TEST CASES
**Endpoint**: `GET http://localhost:8000/verify-live-news`
**Method**: No parameters required

### **Test 1: Basic Functionality**
**Request**: `GET http://localhost:8000/verify-live-news`

**Expected Response**:
```json
[
  {
    "news": "article title and description combined",
    "prediction": "Fake or Real",
    "confidence": 0.95
  },
  // ... more articles
]
```

**Verification Points**:
- Response should be an array
- Each item should have `news`, `prediction`, `confidence` fields
- Should process 50-100 articles (depends on API response)
- Confidence should be between 0.0 and 1.0

---

### **Test 2: Error Handling**

#### **API Key Issues**
- **Scenario**: NewsAPI key is invalid/expired
- **Expected**: HTTP 500 or 404 with appropriate error message

#### **Network Issues**
- **Scenario**: No internet connection
- **Expected**: HTTP 500 with "Failed to verify live news"

#### **Model Loading Issues**
- **Scenario**: Model files missing
- **Expected**: HTTP 500 with "ML model not ready"

---

### **Test 3: Performance Testing**

#### **Response Time**
- **Expected**: Response within 10-30 seconds (depends on API speed)
- **Note**: First call might be slower due to model loading

#### **Large Dataset Handling**
- **Expected**: Should handle 100+ articles without timeout
- **Verification**: All articles should have predictions

---

## 🧪 AUTOMATED TESTING SCRIPT

### **PowerShell Test Commands**

#### **Manual Prediction Tests**
```powershell
# Test obvious fake news
Invoke-RestMethod -Uri "http://localhost:8000/predict" -Method Post -ContentType "application/json" -Body '{"text": "Scientists discover breakthrough cure for cancer using natural ingredients"}' | ConvertTo-Json

# Test realistic news
Invoke-RestMethod -Uri "http://localhost:8000/predict" -Method Post -ContentType "application/json" -Body '{"text": "Federal Reserve raises interest rates by 0.25% to combat inflation"}' | ConvertTo-Json

# Test empty input (should fail)
Invoke-RestMethod -Uri "http://localhost:8000/predict" -Method Post -ContentType "application/json" -Body '{"text": ""}' | ConvertTo-Json
```

#### **Live News Verification**
```powershell
# Test live news verification
Invoke-RestMethod -Uri "http://localhost:8000/verify-live-news" -Method Get | Select-Object -First 5 | ConvertTo-Json -Depth 3

# Get count of processed articles
(Invoke-RestMethod -Uri "http://localhost:8000/verify-live-news" -Method Get).Count
```

#### **API Health Check**
```powershell
# Test API health
Invoke-RestMethod -Uri "http://localhost:8000/" -Method Get | ConvertTo-Json
```

---

## 📊 Expected Results Analysis

### **High Confidence (>0.95)**
- Obvious fake news with sensational language
- Clear conspiracy theories
- Clickbait headlines

### **Medium Confidence (0.80-0.95)**
- Realistic but potentially fake news
- Mixed content articles
- Subtle misinformation

### **Low Confidence (<0.80)**
- Very short or ambiguous text
- Legitimate news that model hasn't seen similar patterns
- Edge cases and unusual formatting

---

## 🎯 Testing Checklist

### **Manual Prediction Tests**
- [ ] Test 5+ obvious fake news examples
- [ ] Test 5+ realistic news examples  
- [ ] Test empty input validation
- [ ] Test very short text
- [ ] Test very long text
- [ ] Test special characters
- [ ] Verify response format

### **Live News Verification Tests**
- [ ] Test basic endpoint functionality
- [ ] Verify response array structure
- [ ] Check article count (50-100 expected)
- [ ] Verify all articles have predictions
- [ ] Test confidence score ranges
- [ ] Check response time

### **Integration Tests**
- [ ] Both endpoints work simultaneously
- [ ] API health check passes
- [ ] No interference between endpoints
- [ ] Error handling works properly

---

## 🐛 Common Issues & Solutions

### **Issue**: All predictions are "Fake"
**Cause**: Model bias toward fake news detection
**Solution**: This is expected behavior given the training data

### **Issue**: Live news returns empty array
**Cause**: NewsAPI rate limit or network issues
**Solution**: Wait a few minutes and retry, check API key

### **Issue**: Slow response times
**Cause**: Model loading on first request
**Solution**: Subsequent requests should be faster

### **Issue**: HTTP 500 errors
**Cause**: Model files missing or corrupted
**Solution**: Ensure model training completed successfully

---

## 📈 Performance Metrics to Track

1. **Accuracy**: Correct predictions vs expected
2. **Confidence Distribution**: High/Medium/Low confidence ratios
3. **Response Time**: API endpoint performance
4. **Error Rate**: Failed requests percentage
5. **Throughput**: Articles processed per second

Use these test cases to thoroughly validate your fake news detection system!
