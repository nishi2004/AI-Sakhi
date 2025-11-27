# ✅ QUICK FIX - Voice Stress Detection

## 🐛 Issues Fixed

1. ✅ **"openModal is not defined"** - Fixed modal opening logic
2. ✅ **Stress level stuck at 3** - Fixed animation tracking
3. ✅ **Updated to use llama3** - Better AI model for accuracy

---

## 🚀 Start Your Application

### **Step 1: Start Ollama (Terminal 1)**
```bash
ollama serve
```
Leave this running!

### **Step 2: Start Flask (Terminal 2)**
```bash
cd c:\Users\ishit\OneDrive\Desktop\majorproject
python app.py
```
Leave this running!

### **Step 3: Open Browser**
```
http://localhost:5000
```

---

## 🎤 Test Voice Stress Detection

### **Method 1: Academic Query Voice (Passive)**

1. Click the **🎤 microphone** button in the Academic Query section
2. Say one of these test phrases:

   **High Stress Test:**
   ```
   "I'm extremely stressed about my three exams tomorrow and I haven't studied at all"
   ```
   
   **Moderate Stress Test:**
   ```
   "I have a lot of homework to finish tonight and I'm a bit worried"
   ```
   
   **Low Stress Test:**
   ```
   "I feel calm and relaxed, everything is going well"
   ```

3. **Expected Result:**
   - Stress Tracker opens automatically
   - Stress level animates from 3 to detected level (7-9 for high stress)
   - Color changes (blue → yellow → red)
   - YouTube videos appear if stress > 5

---

### **Method 2: Stress Tracker Voice (Active)**

1. Click on **"Stress Level Tracker"** card to open it
2. Click **"🎤 Speak to Detect Stress"** button
3. Say a test phrase (same as above)
4. Watch the real-time progress bar
5. See stress level update

---

## 🔍 Check If It's Working

### **Browser Console (F12)**
You should see these logs:
```
[Auto Stress] Analyzing: [your text]
[Auto Stress] Opened stress tracker modal
[Auto Stress] Sending to backend: [your text]
[Auto Stress] Backend response: {stress_score: 8, ...}
[Auto Stress] Stress score received: 8
[Auto Stress] Animating from 3 to 8
```

### **Python Terminal**
You should see:
```
[Stress Analysis] Input text: [your text]
[Stress Analysis] AI raw response: 8|anxious|Multiple stressors...
[Stress Analysis] Parsed - Score: 8, Emotion: anxious
[Stress Analysis] Final result - Score: 8, Emotion: anxious
```

---

## ✅ Success Indicators

When working correctly:

✅ **Stress level changes** from 3 to 7-9 (for stressed phrases)  
✅ **Emoji changes** (😌 → 😰 → 😨)  
✅ **Color transitions** smoothly (green → orange → red)  
✅ **Gauge animates** to new level  
✅ **YouTube videos appear** (3 videos for high stress)  
✅ **Recommendations update** with personalized tips  

---

## 🐛 Still Having Issues?

### **Issue 1: "Cannot connect to AI service"**
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# If not running, start it
ollama serve
```

### **Issue 2: "Model not found"**
```bash
# Check available models
ollama list

# Pull llama3 if missing
ollama pull llama3
```

### **Issue 3: Microphone not working**
- Check browser permissions (click 🔒 in address bar)
- Allow microphone access
- Use Chrome or Edge (best support)
- Ensure you're on localhost or HTTPS

### **Issue 4: Modal doesn't open**
- Open browser console (F12)
- Look for red errors
- Check if `stressLevelModal` element exists:
  ```javascript
  console.log(document.getElementById('stressLevelModal'));
  ```

### **Issue 5: Stress score always 5**
This means AI parsing failed. Check Python console for:
```
[Stress Analysis] Fallback parsing
```

**Solution**: llama3 is better than tinyllama, should work now!

---

## 🎯 Test Commands

### **Quick Browser Console Test**
Open browser console (F12) and run:
```javascript
// Test with high stress phrase
analyzeStressFromVoice("I'm very stressed and overwhelmed with everything", false);
```

Should animate from 3 to 8-9 within 2-3 seconds.

### **Test Backend Directly**
```javascript
fetch('/analyze-stress', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    text: "I'm extremely stressed about my exams"
  })
})
.then(r => r.json())
.then(data => console.log('Score:', data.stress_score, 'Full:', data));
```

Should return: `Score: 8` or `Score: 9`

---

## 📊 Expected Stress Scores

| Your Phrase | Expected Score | Emoji | Color |
|-------------|---------------|-------|-------|
| "I feel calm and relaxed" | 1-2 | 😊 | 🟢 Green |
| "Everything is going well" | 2-3 | 😌 | 🟢 Green |
| "I have some homework" | 5-6 | 😕 | 🟡 Yellow |
| "I'm worried about my test" | 6-7 | 😟 | 🟠 Orange |
| "I'm stressed about exams" | 7-8 | 😰 | 🔴 Red |
| "I'm overwhelmed with work" | 8-9 | 😨 | 🔴 Red |
| "I'm extremely stressed" | 9-10 | 😱 | 🔴 Deep Red |

---

## 🎉 What Should Happen

1. **Click 🎤** → Button turns pink "Listening..."
2. **Speak** → Voice transcribed
3. **Modal opens** → Stress Tracker appears
4. **Progress bar** → 0% → 30% → 70% → 100%
5. **Stress animates** → From 3 to detected level (smooth)
6. **UI updates** → Emoji, color, gauge, text change
7. **Tips appear** → Personalized recommendations
8. **Videos show** → 3 YouTube videos (if stress > 5)

**Total time**: 2-4 seconds

---

## 💡 Pro Tips

### **Get Higher Accuracy**
Use emotional keywords in your speech:
- **Stress words**: stressed, worried, anxious, overwhelmed, frustrated
- **Calm words**: relaxed, calm, peaceful, good, happy
- **Intensity**: very, extremely, really, so, quite

### **Example Good Phrases**
✅ "I'm **really stressed** about my **three exams tomorrow**"  
✅ "I feel **extremely overwhelmed** with all my **assignments**"  
✅ "I'm **very worried** and **anxious** about everything"  

### **Example Bad Phrases** (too vague)
❌ "I have work"  
❌ "Things are happening"  
❌ "I need help"  

---

## 🆘 Emergency Reset

If everything is broken:

```bash
# Stop everything (Ctrl+C in both terminals)

# Clear browser cache
# Press Ctrl+Shift+Delete → Clear cached files

# Restart Ollama
ollama serve

# In new terminal, restart Flask
cd c:\Users\ishit\OneDrive\Desktop\majorproject
python app.py

# Hard refresh browser
# Press Ctrl+F5

# Test again
```

---

## ✅ Checklist Before Testing

- [ ] Ollama is running (`ollama serve`)
- [ ] Flask is running (`python app.py`)
- [ ] Browser is open to `http://localhost:5000`
- [ ] Browser console is open (F12)
- [ ] Microphone permission granted
- [ ] Using Chrome or Edge
- [ ] llama3 model is installed (`ollama list`)

---

## 🎊 It's Working When...

You'll know it's fixed when you say **"I'm very stressed about my exams"** and:

1. ✅ Stress Tracker **opens automatically**
2. ✅ Progress bar **animates** 0% → 100%
3. ✅ Stress level **changes from 3 to 8**
4. ✅ Emoji **changes to 😨**
5. ✅ Color **turns red**
6. ✅ Gauge **fills to 80%**
7. ✅ **3 YouTube videos appear**
8. ✅ Tips say **"High stress detected"**

**All in 2-4 seconds!** 🚀
