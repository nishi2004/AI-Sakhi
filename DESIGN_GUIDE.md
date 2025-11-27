# 🎨 AI SAKHI - Design Guide

## Visual Design Elements

---

## 🎤 Voice Input Button

### Design Specifications

#### Normal State
```
┌──────────────────────────────────┐
│ [Type your question...]     [🎤] │
│                              ↑   │
│                         36px dia │
└──────────────────────────────────┘

Color: linear-gradient(135deg, #667eea, #764ba2)
Shadow: 0 2px 8px rgba(102, 126, 234, 0.3)
Icon: White microphone SVG
Size: 36px × 36px
Position: Absolute right 10px
Border-radius: 50% (perfect circle)
```

#### Listening State
```
┌──────────────────────────────────┐
│ [Type your question...]     [🎤] │
│                              ↑   │
│                         Pulsing! │
└──────────────────────────────────┘

Color: linear-gradient(135deg, #f093fb, #f5576c)
Animation: Pulse (scale 1 → 1.1 → 1)
Duration: 1.5s infinite
Shadow: 0 4px 12px rgba(102, 126, 234, 0.5)
```

#### Hover State
```
Transform: scale(1.1)
Shadow: Enhanced glow
Transition: 0.3s ease
Cursor: pointer
```

---

## 💡 Recommendation System Card

### Sidebar Card Design

```
┌─────────────────────────────┐
│ 💡  Recommendation System   │
│     Get personalized study  │
│     suggestions.            │
└─────────────────────────────┘

Background: linear-gradient(135deg, #ffecd2, #fcb69f)
Border: 1px solid rgba(252, 182, 159, 0.3)
Border-radius: 15px
Padding: 15px
Icon: 💡 (28px)
```

### Hover Effect
```
Transform: translateY(-5px)
Background: linear-gradient(135deg, #ffd89b, #fc9f7f)
Shadow: 0 8px 20px rgba(252, 182, 159, 0.3)
Transition: 0.3s ease
```

---

## 📱 Recommendation Panel

### Panel Structure

```
┌─────────────────────────────────┐
│ ╔═══════════════════════════╗ │ ← Purple gradient header
│ ║ 💡 Smart Recommendations  ║ │   #667eea → #764ba2
│ ║ Based on your query    [×]║ │
│ ╚═══════════════════════════╝ │
│                               │
│ ┌───────────────────────────┐ │ ← Motivational badge
│ │ ✨ Keep learning, you're  │ │   Pink gradient
│ │    doing great!           │ │
│ └───────────────────────────┘ │
│                               │
│ 📚 Recommended Notes          │
│ ┌─────────────────────────┐   │
│ │ 📄 PDF Title            │   │ ← Orange gradient
│ │ 12 pages                │   │
│ └─────────────────────────┘   │
│                               │
│ 🎥 Related Videos             │
│ ┌─────────────────────────┐   │
│ │ [Thumbnail with ▶]      │   │
│ │ Video Title             │   │
│ │ Channel Name            │   │
│ └─────────────────────────┘   │
└─────────────────────────────────┘

Width: 350px
Height: 100vh
Position: Fixed right side
Shadow: -2px 0 15px rgba(0,0,0,0.1)
```

### Header Design
```css
Background: linear-gradient(135deg, #667eea, #764ba2)
Color: white
Padding: 20px
Position: Sticky top
Font-size: 20px
```

### Close Button
```css
Position: Absolute top-right
Background: rgba(255,255,255,0.2)
Size: 30px × 30px
Border-radius: 50%
Color: white
Hover: rgba(255,255,255,0.3)
```

---

## 📄 PDF Recommendation Items

### Design
```
┌─────────────────────────────────┐
│ ┌───┐                           │
│ │📄 │ Photosynthesis Notes      │
│ └───┘ 12 pages                  │
└─────────────────────────────────┘

Background: linear-gradient(135deg, #ffecd2, #fcb69f)
Border-radius: 12px
Padding: 12px
Margin-bottom: 10px
```

### Icon Box
```css
Width: 40px
Height: 40px
Background: white
Border-radius: 8px
Icon: 📄 (20px)
Flex-shrink: 0
```

### Hover Effect
```css
Transform: translateX(-5px)
Shadow: 0 4px 12px rgba(252, 182, 159, 0.3)
Cursor: pointer
Transition: 0.3s ease
```

---

## 🎥 Video Recommendation Items

### Design
```
┌─────────────────────────────────┐
│ ┌─────────────────────────────┐ │
│ │ [Thumbnail Image]           │ │ ← 120px height
│ │         ▶                   │ │ ← Play icon overlay
│ └─────────────────────────────┘ │
│ Video Title Here                │
│ Channel Name                    │
└─────────────────────────────────┘

Background: white
Border: 1px solid #f0f0f0
Border-radius: 12px
Overflow: hidden
```

### Thumbnail
```css
Width: 100%
Height: 120px
Background: linear-gradient(135deg, #667eea, #764ba2)
Position: relative
```

### Play Icon
```css
Position: Absolute center
Size: 40px × 40px
Background: rgba(255,255,255,0.9)
Border-radius: 50%
Color: #f5576c
Icon: ▶ (18px)
```

### Hover Effect
```css
Transform: translateY(-3px)
Shadow: 0 6px 15px rgba(0,0,0,0.1)
Transition: 0.3s ease
```

---

## ✨ Motivational Badge

### Design
```
┌─────────────────────────────────┐
│ ✨ Keep learning, you're doing  │
│    great!                       │
└─────────────────────────────────┘

Background: linear-gradient(135deg, #f093fb, #f5576c)
Color: white
Padding: 8px 15px
Border-radius: 20px
Font-size: 12px
Font-weight: 500
Display: inline-flex
Gap: 6px
```

---

## 🎨 Color Palette

### Primary Colors
```css
Purple: #667eea
Dark Purple: #764ba2
Pink: #f093fb
Dark Pink: #f5576c
Orange: #ffecd2
Dark Orange: #fcb69f
Blue: #4a90e2
```

### Gradients
```css
/* Voice Button Normal */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Voice Button Listening */
background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);

/* Recommendation Card */
background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);

/* PDF Items */
background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);

/* Panel Header */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Motivational Badge */
background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);

/* Sidebar Cards */
background: linear-gradient(135deg, #f0f4ff 0%, #e8f0ff 100%);
```

### Neutral Colors
```css
White: #ffffff
Light Gray: #f7f9fc
Medium Gray: #e0e0e0
Dark Gray: #333333
Text Gray: #666666
Border Gray: #f0f0f0
```

---

## 📐 Spacing & Sizing

### Padding
```css
Small: 8px
Medium: 12px
Large: 15px
XLarge: 20px
XXLarge: 30px
```

### Border Radius
```css
Small: 8px
Medium: 12px
Large: 15px
XLarge: 20px
Circle: 50%
```

### Shadows
```css
/* Light */
box-shadow: 0 2px 8px rgba(0,0,0,0.1);

/* Medium */
box-shadow: 0 4px 12px rgba(0,0,0,0.15);

/* Heavy */
box-shadow: 0 8px 20px rgba(0,0,0,0.2);

/* Colored (Purple) */
box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);

/* Colored (Orange) */
box-shadow: 0 4px 12px rgba(252, 182, 159, 0.3);
```

---

## 🎬 Animations

### Pulse (Voice Button)
```css
@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.1); }
}

Duration: 1.5s
Timing: infinite
Easing: ease-in-out
```

### Slide In (Panel)
```css
/* Hidden */
transform: translateX(100%);

/* Visible */
transform: translateX(0);

Transition: 0.4s ease
```

### Hover Lift (Cards)
```css
/* Normal */
transform: translateY(0);

/* Hover */
transform: translateY(-5px);

Transition: 0.3s ease
```

### Hover Slide (PDF Items)
```css
/* Normal */
transform: translateX(0);

/* Hover */
transform: translateX(-5px);

Transition: 0.3s ease
```

---

## 🔤 Typography

### Font Family
```css
font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
```

### Font Sizes
```css
Main Title: 32px (h1)
Section Title: 24px (h2)
Panel Title: 20px (h3)
Subsection: 16px (h4)
Body: 15px
Small: 13px
Tiny: 11px
```

### Font Weights
```css
Normal: 400
Medium: 500
Semibold: 600
Bold: 700
```

---

## 📱 Responsive Breakpoints

### Desktop (>768px)
```css
.mainContent {
  margin-right: 320px;
  padding: 40px;
}

.recommendationPanel {
  width: 350px;
  right: 320px;
}
```

### Mobile (<768px)
```css
.mainContent {
  margin-right: 0;
  padding: 20px;
}

.recommendationPanel {
  width: 100%;
  right: 0;
  z-index: 2000;
}
```

---

## 🎯 Interactive States

### Buttons
```css
/* Normal */
background: #4a90e2;
cursor: pointer;

/* Hover */
background: #3a7bc8;
transform: scale(1.05);

/* Active */
background: #2a6cb8;
transform: scale(0.98);

/* Disabled */
background: #cccccc;
cursor: not-allowed;
opacity: 0.6;
```

### Input Fields
```css
/* Normal */
border: 2px solid #e0e0e0;

/* Focus */
border: 2px solid #4a90e2;
outline: none;

/* Error */
border: 2px solid #f5576c;
```

---

## ✨ Special Effects

### Glow Effect
```css
box-shadow: 
  0 0 10px rgba(102, 126, 234, 0.3),
  0 0 20px rgba(102, 126, 234, 0.2),
  0 0 30px rgba(102, 126, 234, 0.1);
```

### Glass Morphism
```css
background: rgba(255, 255, 255, 0.1);
backdrop-filter: blur(10px);
border: 1px solid rgba(255, 255, 255, 0.2);
```

### Gradient Text
```css
background: linear-gradient(135deg, #667eea, #764ba2);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
```

---

## 🎨 Icon Guidelines

### Emoji Icons
```
💡 - Ideas, recommendations
📚 - Books, notes, learning
🎥 - Videos, tutorials
📄 - PDF documents
✨ - Motivation, achievement
🎤 - Voice, microphone
▶ - Play, video
🤔 - Questions, thinking
```

### Icon Sizes
```css
Small: 18px
Medium: 20px
Large: 28px
XLarge: 40px
```

---

## 📊 Layout Grid

### Main Layout
```
┌─────────────────────┬──────┬─────────┐
│                     │ Rec  │         │
│   Main Content      │Panel │ Sidebar │
│   (Academic Q&A)    │350px │ 280px   │
│                     │      │         │
└─────────────────────┴──────┴─────────┘
     Flexible width    Fixed   Fixed
```

### Spacing
```css
Content padding: 40px
Card gap: 15px
Section gap: 25px
Item gap: 10px
```

---

## 🎯 Accessibility

### Color Contrast
```css
/* Text on white */
color: #333333; /* AAA compliant */

/* White on purple */
color: #ffffff; /* AAA compliant */

/* Text on light background */
color: #666666; /* AA compliant */
```

### Focus States
```css
:focus {
  outline: 2px solid #4a90e2;
  outline-offset: 2px;
}
```

### Touch Targets
```css
/* Minimum size */
min-width: 44px;
min-height: 44px;
```

---

## 🎨 Design Principles

### 1. Consistency
- Same border-radius across components
- Consistent spacing system
- Unified color palette
- Matching animation timing

### 2. Hierarchy
- Clear visual weight
- Size indicates importance
- Color draws attention
- Spacing creates groups

### 3. Feedback
- Hover states on all interactive elements
- Loading states for async operations
- Success/error messages
- Visual confirmation of actions

### 4. Delight
- Smooth animations
- Colorful gradients
- Motivational messages
- Playful icons

---

## ✅ Design Checklist

- [ ] All gradients render smoothly
- [ ] Animations run at 60fps
- [ ] Colors are vibrant and consistent
- [ ] Spacing follows system
- [ ] Typography is readable
- [ ] Icons are clear
- [ ] Hover effects work
- [ ] Focus states visible
- [ ] Mobile responsive
- [ ] Accessible contrast
- [ ] Touch targets adequate
- [ ] Loading states present

---

**Your AI SAKHI has a beautiful, student-friendly design! 🎨✨**
