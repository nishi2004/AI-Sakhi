# YouTube Stress Relief Videos Feature

## Overview
Automatically displays curated YouTube video recommendations for stress relief when the user's stress level is above 5. Videos are tailored to the stress intensity level.

## How It Works

### Trigger Conditions
Videos appear when stress level > 5 through:
1. **Voice-based stress detection** - AI analyzes speech and sets stress level
2. **Manual slider adjustment** - User moves slider above 5

### Video Categories

#### High Stress (Level 8-10)
**Focus**: Immediate calming and anxiety relief

**Recommended Videos**:
1. **5-Minute Breathing Exercise for Anxiety Relief**
   - Channel: Goodful
   - Duration: 5:00
   - Link: https://www.youtube.com/watch?v=odADwWzHR24
   - Purpose: Quick breathing technique to reduce anxiety

2. **10 Minute Guided Meditation for Stress Relief**
   - Channel: The Mindful Movement
   - Duration: 10:23
   - Link: https://www.youtube.com/watch?v=z6X5oEIg6Ak
   - Purpose: Calm your mind with guided meditation

3. **Yoga for Stress Relief - 15 Minute Practice**
   - Channel: Yoga With Adriene
   - Duration: 15:42
   - Link: https://www.youtube.com/watch?v=4pKly2JojMw
   - Purpose: Gentle yoga to release tension

#### Moderate Stress (Level 6-7)
**Focus**: Energy management and relaxation

**Recommended Videos**:
1. **5 Minute Desk Yoga - Stress Relief at Work**
   - Channel: Yoga With Adriene
   - Duration: 5:31
   - Link: https://www.youtube.com/watch?v=lEQHYvTLdGg
   - Purpose: Quick yoga stretches for desk workers

2. **10 Minute Morning Yoga for Energy**
   - Channel: Yoga With Adriene
   - Duration: 10:15
   - Link: https://www.youtube.com/watch?v=VaoV1PrYft4
   - Purpose: Energizing morning routine

3. **Relaxing Music for Stress Relief**
   - Channel: Yellow Brick Cinema
   - Duration: 3:00:00
   - Link: https://www.youtube.com/watch?v=1ZYbU82GVz4
   - Purpose: Peaceful background music for studying

## UI Features

### Video Card Design
Each video displays:
- **Thumbnail**: YouTube video thumbnail with play button overlay
- **Duration badge**: Shows video length in bottom-right corner
- **Title**: Clear, descriptive video title
- **Channel name**: Creator/channel information
- **Description**: Brief explanation of video purpose

### Interactive Elements
- **Hover effects**: Cards lift and show blue border on hover
- **Click to open**: Clicking any card opens video in new YouTube tab
- **Smooth animations**: Fade-in effect when videos appear
- **Auto-scroll**: Page smoothly scrolls to videos section

### Visual Feedback
- Section appears with fade-in animation
- Cards have smooth hover transitions
- Play button overlay indicates clickability
- Professional YouTube-style layout

## User Experience Flow

### Scenario 1: Voice Detection
1. User clicks "🎤 Detect via Voice"
2. Speaks: "I'm feeling overwhelmed with all my assignments"
3. AI detects stress level: 8
4. Stress slider animates to level 8
5. **Videos section appears automatically**
6. Shows 3 high-stress relief videos
7. Page scrolls to videos section
8. User clicks video → Opens in YouTube

### Scenario 2: Manual Slider
1. User moves slider to level 7
2. Emoji changes to 😰
3. Tips update to stress management
4. **Videos section appears**
5. Shows 3 moderate-stress videos
6. User can browse and select

### Scenario 3: Stress Decreases
1. User moves slider from 7 to 4
2. Emoji changes to 😐
3. Tips update to positive messages
4. **Videos section disappears**
5. Clean, uncluttered interface

## Technical Implementation

### HTML Structure
```html
<div id="stressVideosSection" style="display: none;">
  <h4>📺 Recommended Stress Relief Videos</h4>
  <div id="stressVideosContent">
    <!-- Video cards dynamically inserted here -->
  </div>
</div>
```

### JavaScript Functions

#### showStressReliefVideos(stressLevel)
- Takes stress level as parameter
- Selects appropriate video set (high vs moderate)
- Generates HTML for video cards
- Displays section with animation
- Auto-scrolls to videos

#### hideStressReliefVideos()
- Hides video section when stress < 6
- Keeps UI clean for low-stress states

#### Video Card Template
```javascript
{
  title: "Video Title",
  channel: "Channel Name",
  thumbnail: "YouTube thumbnail URL",
  url: "YouTube video URL",
  duration: "MM:SS",
  description: "Brief description"
}
```

### Integration Points
1. **Voice stress detection**: Calls `showStressReliefVideos()` after AI analysis
2. **Manual slider**: Triggers on `input` event
3. **Stress level updates**: Automatically shows/hides based on threshold

## Benefits

### For Students
- **Immediate relief**: Quick access to proven stress-reduction techniques
- **Variety of options**: Breathing, meditation, yoga, music
- **Time-appropriate**: Videos range from 5 minutes to 3 hours
- **Expert guidance**: Curated from popular wellness channels

### For Learning
- **Contextual help**: Videos appear exactly when needed
- **Non-intrusive**: Only shows when stress is elevated
- **Easy access**: One click to YouTube
- **Professional content**: Trusted wellness creators

## Customization Options

### Adding New Videos
To add more videos, edit the `showStressReliefVideos()` function:

```javascript
videos = [
  {
    title: "Your Video Title",
    channel: "Channel Name",
    thumbnail: "https://img.youtube.com/vi/VIDEO_ID/mqdefault.jpg",
    url: "https://www.youtube.com/watch?v=VIDEO_ID",
    duration: "MM:SS",
    description: "Description"
  }
];
```

### Changing Stress Threshold
Currently triggers at level > 5. To change:
```javascript
if (level > YOUR_THRESHOLD) {
  showStressReliefVideos(level);
}
```

### Video Categories
Add more stress level ranges:
```javascript
if (stressLevel > 9) {
  // Emergency stress relief
} else if (stressLevel > 7) {
  // High stress
} else if (stressLevel > 5) {
  // Moderate stress
}
```

## Popular Video Channels Used

1. **Yoga With Adriene**
   - 12M+ subscribers
   - Focus: Accessible yoga for all levels
   - Style: Friendly, encouraging

2. **The Mindful Movement**
   - 2M+ subscribers
   - Focus: Guided meditations
   - Style: Calming, professional

3. **Goodful**
   - 9M+ subscribers
   - Focus: Wellness and self-care
   - Style: Quick, practical tips

4. **Yellow Brick Cinema**
   - 7M+ subscribers
   - Focus: Relaxing music
   - Style: Ambient, peaceful

## Best Practices

### For Users
1. **Try different videos** - Find what works for you
2. **Use headphones** - Better immersion
3. **Find quiet space** - Maximize benefit
4. **Follow along** - Don't just watch
5. **Regular practice** - Build a routine

### For Developers
1. **Keep videos updated** - Check if links work
2. **Monitor engagement** - Track which videos help most
3. **Add variety** - Different styles for different preferences
4. **Test thumbnails** - Ensure images load properly
5. **Consider accessibility** - Add captions info

## Future Enhancements

### Potential Features
- [ ] User favorites/bookmarks
- [ ] Video history tracking
- [ ] Personalized recommendations based on past choices
- [ ] Integration with user's YouTube account
- [ ] Offline video suggestions
- [ ] Multi-language video support
- [ ] Video completion tracking
- [ ] Stress level tracking after watching

### Advanced Ideas
- [ ] AI-powered video selection based on specific stressors
- [ ] Time-of-day appropriate videos
- [ ] Study break timer with video recommendations
- [ ] Community-rated effectiveness
- [ ] Integration with calendar for scheduled breaks

## Analytics Opportunities

Track:
- Which videos are clicked most
- Stress levels before/after watching
- Time spent on videos
- User preferences by stress level
- Effectiveness of different video types

## Accessibility

- **Keyboard navigation**: Tab through video cards
- **Screen readers**: Descriptive alt text on thumbnails
- **Color contrast**: Meets WCAG standards
- **Focus indicators**: Clear visual feedback
- **Responsive design**: Works on all screen sizes

## Performance

- **Lazy loading**: Thumbnails load from YouTube CDN
- **Minimal JavaScript**: Efficient DOM manipulation
- **No video embedding**: Reduces page weight
- **Fast rendering**: Simple HTML structure
- **Smooth animations**: CSS transitions

## Privacy & Security

- **No tracking**: Videos open in new tab
- **No cookies**: No video data stored
- **External links**: Clear indication of YouTube navigation
- **User control**: Manual trigger via stress level
- **No autoplay**: User must click to watch
