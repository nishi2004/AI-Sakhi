# Stress Detection Debugging Guide

## 🐛 Issue: Stress Level Stuck at 3

If your stress level is not updating when you speak, follow these debugging steps:

---

## ✅ Step 1: Check Browser Console

1. **Open Developer Tools**:
   - Press `F12` or `Ctrl+Shift+I` (Windows)
   - Go to the **Console** tab

2. **Look for these log messages** when you speak:
   ```
   [Auto Stress] Analyzing: [your spoken text]
   [Auto Stress] Sending to backend: [your spoken text]
   [Auto Stress] Backend response: {stress_score: X, emotion: "...", ...}
   [Auto Stress] Stress score received: X
   [Auto Stress] Animating from 3 to X
   ```

3. **Common Issues**:

   **Issue A: No logs appear**
   - **Problem**: Voice recognition not working
   - **Solution**: 
     - Check microphone permissions in browser
     - Ensure you're using HTTPS or localhost
     - Try Chrome or Edge (best support)

   **Issue B: "Backend returned 500"**
   - **Problem**: Backend error
   - **Solution**: Check Python console (Step 2)

   **Issue C: "Invalid stress score"**
   - **Problem**: Backend returning bad data
   - **Solution**: Check Python console (Step 2)

---

## ✅ Step 2: Check Python Backend Console

1. **Look for these messages** in your terminal where `python app.py` is running:

   ```
   [Stress Analysis] Input text: [your spoken text]
   [Stress Analysis] AI raw response: [AI response]
   [Stress Analysis] Parsed parts: ['score', 'emotion', 'reason']
   [Stress Analysis] Parsed - Score: X, Emotion: anxious
   [Stress Analysis] Final result - Score: X, Emotion: anxious
   [Stress Analysis] Returning to frontend: {...}
   ```

2. **Common Issues**:

   **Issue A: No logs appear**
   - **Problem**: Request not reaching backend
   - **Solution**: 
     - Check if Flask is running: `python app.py`
     - Verify URL: http://localhost:5000
     - Check browser Network tab for failed requests

   **Issue B: "Connection Error" or "Timeout"**
   - **Problem**: Ollama not running
   - **Solution**:
     ```bash
     # Start Ollama
     ollama serve
     
     # In another terminal, verify model is loaded
     ollama list
     
     # If tinyllama not there, pull it
     ollama pull tinyllama
     ```

   **Issue C: "Fallback parsing"**
   - **Problem**: AI response format incorrect
   - **Solution**: See Step 3

---

## ✅ Step 3: Check Ollama AI Response

1. **Test Ollama directly**:
   ```bash
   ollama run tinyllama "Analyze stress: I'm worried about my exams. Format: SCORE|EMOTION|REASON"
   ```

2. **Expected output**:
   ```
   7|anxious|Exam worry mentioned with concern indicators
   ```

3. **If output is wrong**:
   - AI might not follow format
   - Try a different model:
     ```bash
     # Try llama2 (better but slower)
     ollama pull llama2
     
     # Update app.py line 71:
     # model=os.getenv("OLLAMA_MODEL", "llama2:latest")
     ```

---

## ✅ Step 4: Test with Specific Phrases

Try speaking these **test phrases** that should trigger different stress levels:

### **Low Stress (1-3)**
- "I feel calm and relaxed"
- "Everything is going well today"
- "I'm in a good mood"

### **Moderate Stress (5-6)**
- "I have some homework to finish"
- "I'm a bit worried about my test"
- "I have a lot of work today"

### **High Stress (8-10)**
- "I'm very stressed about my three exams tomorrow"
- "I'm overwhelmed with all my assignments"
- "I'm really anxious and worried about everything"

**Important**: Use **emotional keywords** like:
- stressed, worried, anxious, overwhelmed
- calm, relaxed, good
- frustrated, tired, exhausted

---

## ✅ Step 5: Manual Test (Bypass Voice)

Test the backend directly to isolate the issue:

1. **Open browser console** (F12)

2. **Run this code**:
   ```javascript
   // Test high stress
   fetch('/analyze-stress', {
     method: 'POST',
     headers: {'Content-Type': 'application/json'},
     body: JSON.stringify({
       text: "I'm very stressed about my exams tomorrow and I'm really worried"
     })
   })
   .then(r => r.json())
   .then(data => {
     console.log('Stress Score:', data.stress_score);
     console.log('Full Response:', data);
   });
   ```

3. **Expected output**:
   ```
   Stress Score: 8
   Full Response: {stress_score: 8, emotion: "anxious", ...}
   ```

4. **If this works but voice doesn't**:
   - Problem is with voice recognition
   - Check microphone permissions
   - Try different browser

---

## ✅ Step 6: Check for JavaScript Errors

1. **Browser Console** → Look for red errors

2. **Common errors**:

   **Error: "Cannot read property 'style' of null"**
   - **Problem**: Missing HTML element
   - **Solution**: Ensure all IDs exist:
     - `stressEmoji`
     - `stressLevelText`
     - `stressGaugeCircle`
     - `stressScoreText`

   **Error: "updateStressUI is not defined"**
   - **Problem**: Function not loaded
   - **Solution**: Check if ui.html loaded completely

---

## ✅ Step 7: Verify HTML Elements Exist

1. **Browser Console** → Run:
   ```javascript
   console.log('Emoji:', document.getElementById('stressEmoji'));
   console.log('Text:', document.getElementById('stressLevelText'));
   console.log('Gauge:', document.getElementById('stressGaugeCircle'));
   console.log('Score:', document.getElementById('stressScoreText'));
   ```

2. **All should show HTML elements**, not `null`

3. **If any are null**:
   - Check `templates/ui.html` for missing IDs
   - Ensure modal is in the HTML

---

## ✅ Step 8: Force Update Test

1. **Browser Console** → Run:
   ```javascript
   // Force update to level 8
   updateStressUI(8, true);
   ```

2. **Expected result**:
   - Emoji changes to 😨
   - Text changes to "Very Stressed"
   - Gauge fills to 80%
   - Color changes to red

3. **If this works**:
   - UI functions are fine
   - Problem is with backend or voice recognition

---

## 🔧 Quick Fixes

### **Fix 1: Restart Everything**
```bash
# Stop Flask (Ctrl+C)
# Stop Ollama (Ctrl+C)

# Start Ollama
ollama serve

# In new terminal, start Flask
python app.py

# Refresh browser (Ctrl+F5 for hard refresh)
```

### **Fix 2: Clear Browser Cache**
```
1. Press Ctrl+Shift+Delete
2. Select "Cached images and files"
3. Click "Clear data"
4. Refresh page (Ctrl+F5)
```

### **Fix 3: Check Ollama Model**
```bash
# List models
ollama list

# If tinyllama not there
ollama pull tinyllama

# Test it
ollama run tinyllama "Hello"
```

### **Fix 4: Use Better Model**
```bash
# Pull llama2 (more accurate)
ollama pull llama2

# Update app.py line 71:
model=os.getenv("OLLAMA_MODEL", "llama2:latest")
```

---

## 📊 Expected Flow

When everything works correctly:

```
1. Click 🎤 → Button turns pink "Listening..."
2. Speak → Voice transcribed to text
3. Text sent to backend → Progress bar 0% → 30%
4. Backend calls Ollama → Progress bar 30% → 70%
5. AI analyzes sentiment → Returns score
6. Progress bar → 100%
7. Stress level animates from 3 to [detected score]
8. UI updates: emoji, color, gauge, text
9. Recommendations appear
10. YouTube videos show (if score > 5)
```

**Total time**: 2-4 seconds

---

## 🆘 Still Not Working?

### **Check These Files**:

1. **`app.py`** - Lines 797-986
   - Ensure `/analyze-stress` endpoint exists
   - Check for syntax errors

2. **`templates/ui.html`** - Lines 1773-2312
   - Ensure `analyzeStressFromVoice()` function exists
   - Check for JavaScript errors

3. **Ollama Service**:
   ```bash
   # Check if running
   curl http://localhost:11434/api/tags
   
   # Should return list of models
   ```

### **Get Detailed Logs**:

Add this to browser console for verbose logging:
```javascript
// Enable all logs
localStorage.setItem('debug', 'true');

// Then speak and check console
```

---

## 📝 Report Issue

If still stuck, provide these details:

1. **Browser Console Logs** (F12 → Console tab)
2. **Python Terminal Output** (where app.py runs)
3. **Ollama Status**: `ollama list`
4. **Browser**: Chrome/Firefox/Edge/Safari
5. **What you said** (exact words)
6. **What happened** (stuck at 3, error message, etc.)

---

## ✅ Success Indicators

You'll know it's working when:

✅ Stress level **changes** from 3 to different number  
✅ Emoji **changes** based on stress  
✅ Color **transitions** smoothly (blue → yellow → red)  
✅ Gauge **animates** to new level  
✅ Recommendations **update** dynamically  
✅ YouTube videos **appear** when stress > 5  
✅ Console shows: `[Auto Stress] Animating from 3 to X`  

---

## 🎯 Quick Test Command

Run this in browser console for instant test:
```javascript
// Simulate voice input with high stress
analyzeStressFromVoice("I'm extremely stressed and overwhelmed with all my work and exams", false);
```

Should animate from 3 to 8-9 within 2-3 seconds.
