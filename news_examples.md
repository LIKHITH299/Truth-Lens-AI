# 📰 Fake News Detection - Test Examples

## 🚨 FAKE NEWS EXAMPLES
*(These should be predicted as "Fake")*

### **Health & Medical Misinformation**
1. "Scientists discover breakthrough cure for cancer using natural ingredients that big pharma doesn't want you to know about"
2. "Miracle weight loss pill melts fat overnight while you sleep - doctors hate this one weird trick"
3. "COVID-19 vaccine causes infertility and changes your DNA permanently"
4. "Drinking bleach cures all diseases according to secret government study"
5. "Essential oils can replace antibiotics and treat all infections naturally"

### **Political & Government Conspiracy**
6. "President arrested in secret midnight raid, mainstream media covering up the truth"
7. "Government admits to controlling weather through chemtrails and HAARP technology"
8. "Deep state operatives planning coup to overthrow democratically elected government"
9. "Politician caught in human trafficking ring - evidence being suppressed"
10. "Election was stolen through massive voter fraud, proof coming soon"

### **Celebrity & Sensational Gossip**
11. "Celebrity dies in shocking accident - click here for exclusive photos and details"
12. "Famous actor caught in scandalous affair with co-star, leaked videos inside"
13. "Pop star secretly married to alien, reveals in shocking interview"
14. "TV personality found dead under mysterious circumstances, police covering up truth"
15. "Celebrity weight loss secret revealed - it's not diet or exercise!"

### **Science & Technology Hoaxes**
16. "Breaking: Alien spacecraft found in Area 51, government confirms existence of extraterrestrial life"
17. "Ancient civilization discovered under Antarctica with advanced technology"
18. "Scientists invent time machine, successfully travel to future and back"
19. "NASA confirms moon is actually a hologram created by ancient aliens"
20. "Quantum computer breaks all encryption, internet security compromised"

### **Financial & Investment Scams**
21. "Bitcoin will reach $1 million by next week according to anonymous insider source"
22. "Get rich quick scheme turns $100 into $10,000 in one week guaranteed"
23. "Secret investment strategy makes millionaires overnight - limited spots available"
24. "Stock market crash predicted by mysterious trader who's never been wrong"
25. "New cryptocurrency will make early investors billionaires by end of year"

### **Supernatural & Paranormal**
26. "Ghost caught on camera in haunted house, scientists cannot explain phenomenon"
27. "Nostradamus prediction for 2024 comes true - world ending next month"
28. "Psychic solves murder case that police couldn't crack for decades"
29. "Bigfoot finally captured alive in Oregon forest, DNA tests shock scientists"
30. "Mermaid found washed ashore, government immediately covers up discovery"

---

## 📰 REAL NEWS EXAMPLES  
*(These should be predicted as "Real" - written in standard journalistic style)*

### **Politics & Government**
1. "Federal Reserve raises interest rates by 0.25% to combat inflation"
2. "Congress passes bipartisan infrastructure bill with $1.2 trillion investment"
3. "Local elections scheduled for next month with record voter registration"
4. "Supreme Court hears arguments on major environmental regulation case"
5. "City council approves new public transportation funding initiative"

### **Business & Economy**
6. "Stock market closes higher as tech companies report quarterly earnings"
7. "Unemployment rate drops to 3.5% according to Labor Department report"
8. "Major corporation announces merger pending regulatory approval"
9. "Federal Reserve signals potential rate cuts in upcoming meetings"
10. "Consumer prices rise 0.3% in latest inflation report"

### **Science & Technology**
11. "Scientists publish research on climate change impacts in Nature journal"
12. "University announces breakthrough in renewable energy research"
13. "SpaceX launches satellite constellation for global internet coverage"
14. "Researchers develop new battery technology with longer lifespan"
15. "Medical study shows promising results for Alzheimer's treatment"

### **Health & Medicine**
16. "Health officials recommend flu shots as winter season approaches"
17. "FDA approves new treatment for rare genetic disease"
18. "Hospital implements new AI system for diagnostic imaging"
19. "Study finds link between exercise and improved mental health outcomes"
20. "Pharmaceutical company begins clinical trials for COVID-19 variant vaccine"

### **Sports & Entertainment**
21. "Sports team wins championship in final match with overtime victory"
22. "Movie breaks box office records with $200 million opening weekend"
23. "Athlete signs record-breaking contract worth $300 million"
24. "Music festival announces lineup for upcoming summer event"
25. "Olympic committee adds new sports for 2028 games"

### **Local & Community News**
26. "New highway construction project approved by city council"
27. "Local school district receives grant for STEM education programs"
28. "Community food bank serves record number of families during holidays"
29. "Police department implements new body camera policy"
30. "Public library expands hours with increased city funding"

---

## 🧪 TESTING TIPS

### **Characteristics of FAKE NEWS:**
- **Sensational headlines** with exclamation points
- **Clickbait language** ("you won't believe", "shocking", "secret")
- **Unverifiable claims** from "anonymous sources"
- **Emotional manipulation** (fear, anger, excitement)
- **Grammar errors** and poor writing quality
- **Conspiracy theories** about hidden agendas
- **Miracle claims** about health, wealth, or technology

### **Characteristics of REAL NEWS:**
- **Factual and objective** language
- **Specific details** (dates, numbers, locations)
- **Named sources** and official statements
- **Balanced reporting** with multiple perspectives
- **Professional writing** with proper grammar
- **Verifiable information** from credible sources
- **No sensationalism** or emotional manipulation

### **How to Test:**
1. Copy and paste each example into the web interface
2. Note the prediction and confidence score
3. Check if predictions match expected categories
4. Pay attention to confidence levels
5. Test edge cases and borderline examples

### **Expected Performance:**
- **High confidence (>0.95)** for obvious fake news
- **Medium confidence (0.80-0.95)** for subtle cases
- **Lower confidence (<0.80)** may indicate model uncertainty
- **Real news** should be harder to classify and may have lower confidence

---

## 📊 Sample Test Results Format

```
Text: "Scientists discover breakthrough cure for cancer using natural ingredients"
Expected: Fake
Predicted: Fake
Confidence: 1.0000
Result: ✅ Correct

Text: "Federal Reserve raises interest rates by 0.25% to combat inflation"
Expected: Real  
Predicted: Fake
Confidence: 1.0000
Result: ❌ Incorrect (Model Bias)
```

Use these examples to thoroughly test and verify your fake news detection system!
