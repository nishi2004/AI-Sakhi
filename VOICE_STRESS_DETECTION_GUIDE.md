# Voice-Based Stress Detection Feature

## Overview
This feature uses AI-powered sentiment analysis to automatically detect stress levels from voice input and provide personalized recommendations.

## How It Works

### 1. Voice Input
- Click the **"🎤 Detect via Voice"** button in the stress tracker section
- Speak naturally about how you're feeling (e.g., "I have three exams tomorrow and I'm feeling overwhelmed")
- The system captures your speech using the browser's speech recognition API

### 2. AI Sentiment Analysis
- Your speech is transcribed to text
- The text is sent to the backend `/analyze-stress` endpoint
- AI analyzes:
  - **Tone**: Word choice and emotional indicators
  - **Content**: Specific stressors mentioned
  - **Context**: Overall emotional state

### 3. Stress Score Calculation
- AI generates a stress score from 1-10:
  - **1-3**: Very calm and relaxed
  - **4-5**: Comfortable, slight tension
  - **6-7**: Moderate to high stress
  - **8-10**: Very stressed to overwhelmed

### 4. Dynamic UI Updates (Real-time)
- **Stress slider**: Smoothly animates to the detected level
- **Emoji**: Changes to reflect emotional state (😊 → 😰)
- **Status message**: Updates with personalized message
- **Border color**: Changes based on stress level (green → yellow → red)

### 5. Personalized Recommendations
Based on the stress score, the system displays:

#### High Stress (8-10)
- 🧘 4-7-8 breathing technique
- 🚶 Take a 5-minute walk
- 💧 Drink water and stretch
- 📝 Write down top 3 priorities
- 🎵 Listen to calming music

#### Moderate Stress (6-7)
- ⏸️ Take a 2-minute break
- 🌬️ Practice deep breathing
- 💪 Light stretching
- ☕ Have a healthy snack
- ✅ Celebrate a small win

#### Low Stress (4-5)
- ⭐ You're in a great state!
- 🎯 Perfect time for challenging tasks
- 📚 Your focus is strong
- 🌟 Maintain momentum

#### Very Calm (1-3)
- 🌈 Optimal state for learning
- 💎 Perfect mindset for deep work
- 🚀 Channel this calmness
- ✨ Mental clarity at peak

## Example Usage

### Example 1: High Stress
**User says**: "I have so much work to do and I don't know where to start. I'm feeling really anxious about my deadlines."

**AI Analysis**:
- Stress Score: 8
- Emotion: Anxious
- Reason: Multiple tasks with time pressure and uncertainty

**Result**: 
- Slider moves to 8
- Emoji changes to 😨
- Shows urgent stress relief tips
- Border turns red

### Example 2: Calm State
**User says**: "I just finished my study session and I feel pretty good about what I learned today."

**AI Analysis**:
- Stress Score: 2
- Emotion: Calm
- Reason: Positive reflection and sense of accomplishment

**Result**:
- Slider moves to 2
- Emoji changes to 😌
- Shows positive reinforcement
- Border stays green

## Technical Details

### Backend Endpoint
```
POST /analyze-stress
Content-Type: application/json

{
  "text": "user's transcribed speech"
}
```

**Response**:
```json
{
  "stress_score": 7,
  "emotion": "anxious",
  "reason": "Multiple urgent tasks mentioned",
  "message": "Moderate stress detected...",
  "recommendations": ["🧘 Try breathing...", "..."]
}
```

### Frontend Features
- **Speech Recognition**: Uses Web Speech API
- **Smooth Animations**: 20-step interpolation for stress level changes
- **Real-time Updates**: No page refresh required
- **Error Handling**: Graceful fallbacks for API failures
- **Browser Compatibility**: Works in Chrome, Edge, Safari

## Browser Requirements
- Microphone access permission
- Speech Recognition API support (Chrome, Edge, Safari)
- JavaScript enabled

## Privacy Note
- Voice data is only used for real-time analysis
- No recordings are stored
- Transcriptions are processed locally and sent as text only

## Tips for Best Results
1. **Speak clearly** for 5-10 seconds
2. **Describe your feelings** honestly
3. **Mention specific stressors** if any
4. **Use natural language** - no need for keywords
5. **Try in a quiet environment** for better recognition

## Troubleshooting

### "Microphone access denied"
- Check browser permissions
- Allow microphone access when prompted

### "No speech detected"
- Speak louder or closer to microphone
- Check microphone is working

### "Analysis failed"
- Check internet connection
- Ensure Ollama is running (`ollama serve`)
- Try again in a few seconds

## Future Enhancements
- Multi-language support
- Voice tone analysis (pitch, speed)
- Historical stress tracking
- Personalized recommendations based on patterns
