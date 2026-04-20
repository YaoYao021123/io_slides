# Theme: Obsidian Ember

Warm, prestigious, finance-worthy. The amber/copper accent feels like a well-aged whiskey — confident without being loud. Excellent for investment pitches, portfolio reviews, and anything that needs to convey authority and warmth simultaneously.

## CSS Custom Properties

```css
:root {
  /* Accent */
  --accent: #D97706;
  --accent-light: #F59E0B;
  --accent-lighter: #FBBF24;
  --accent-dark: #B45309;
  --accent-rgb: 217, 119, 6;

  /* Semantic */
  --success: #10B981;
  --warning: #F59E0B;
  --danger: #EF4444;
  --info: #06B6D4;

  /* Surfaces */
  --surface-card: rgba(30, 41, 59, 0.9);
  --surface-chart: rgba(15, 23, 42, 0.5);
  --border-card: rgba(217, 119, 6, 0.3);
  --border-chart: rgba(217, 119, 6, 0.2);
  --border-card-hover: rgba(217, 119, 6, 0.5);
  --bg-accent-tinted: rgba(217, 119, 6, 0.1);
  --bg-accent-tinted-strong: rgba(217, 119, 6, 0.15);

  /* Text */
  --text-primary: #E5E7EB;
  --text-emphasis: #FFFFFF;
  --text-accent: #D97706;
  --text-muted: #64748B;

  /* Foundation */
  --bg-dark: #000001;
  --bg-card: rgba(30, 41, 59, 0.9);
}
```

## Chart.js Palette

```javascript
const chartColors = {
  primary: '#D97706',     // Amber
  secondary: '#F59E0B',   // Yellow-amber
  tertiary: '#10B981',    // Emerald (success/growth)
  quaternary: '#06B6D4',  // Cyan (info/contrast)
  quinary: '#EF4444',     // Red (danger/loss)
  senary: '#8B5CF6',      // Violet (occasional contrast)
};
```

## Pre-built component CSS

### Cover slide title gradient
```css
.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  background: linear-gradient(135deg, #D97706, #F59E0B);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
```

### Part announcement card
```css
.part-announcement {
  background: rgba(217, 119, 6, 0.9);
  border: 2px solid rgba(217, 119, 6, 0.3);
  border-radius: 24px; padding: 48px 64px; max-width: 1536px;
}
```

### Key metric card
```css
.key-metric-card {
  background: rgba(217, 119, 6, 0.15);
  border: 2px solid rgba(217, 119, 6, 0.4);
  border-radius: 16px; padding: 14px;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
}
.key-metric-value { font-size: 34px; font-weight: 900; color: #D97706; margin-bottom: 6px; }
```

### Insight section (left-border style)
```css
.insight-section {
  background: rgba(217, 119, 6, 0.1);
  border-left: 4px solid #D97706;
  padding: 12px; border-radius: 6px;
}
```

### Grid panel hover
```css
.grid-panel {
  transition: all 0.25s ease;
}
.grid-panel:hover {
  box-shadow: 0 8px 25px rgba(217, 119, 6, 0.15);
  border-color: rgba(217, 119, 6, 0.5);
}
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Fund Name</h1>
      <h2 class="subtitle">Professional Asset Management</h2>
      <div class="team-section" style="background:rgba(30,41,59,.9);border:2px solid rgba(217,119,6,.3);border-radius:24px;padding:24px;">
        <h3 class="team-title" style="color:#D97706;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(217,119,6,.1);border:1px solid rgba(217,119,6,.3);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#E5E7EB;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#D97706;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#64748B;">Date</div>
    </div>
  </div>
</div>
```
