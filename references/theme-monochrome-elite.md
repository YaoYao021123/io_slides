# Theme: Monochrome Elite

Minimalist authority, lets content speak. No color crutches — just structure, hierarchy, and white space. The silver/white accent on dark backgrounds creates an "old money" aesthetic. Best for executive summaries, board presentations, or any context where the message itself is the star.

## CSS Custom Properties

```css
:root {
  /* Accent — silver/white */
  --accent: #D1D5DB;
  --accent-light: #E5E7EB;
  --accent-lighter: #F3F4F6;
  --accent-dark: #9CA3AF;
  --accent-rgb: 209, 213, 219;

  /* Semantic — subtle tints for meaning */
  --success: #6EE7B7;     /* Muted green */
  --warning: #FCD34D;     /* Muted yellow */
  --danger: #FCA5A5;      /* Muted red */
  --info: #93C5FD;        /* Muted blue */

  /* Surfaces */
  --surface-card: rgba(30, 41, 59, 0.9);
  --surface-chart: rgba(15, 23, 42, 0.5);
  --border-card: rgba(209, 213, 219, 0.2);
  --border-chart: rgba(209, 213, 219, 0.1);
  --border-card-hover: rgba(209, 213, 219, 0.4);
  --bg-accent-tinted: rgba(209, 213, 219, 0.06);
  --bg-accent-tinted-strong: rgba(209, 213, 219, 0.1);

  /* Text */
  --text-primary: #E5E7EB;
  --text-emphasis: #FFFFFF;
  --text-accent: #D1D5DB;
  --text-muted: #64748B;

  /* Foundation */
  --bg-dark: #000001;
  --bg-card: rgba(30, 41, 59, 0.9);
}
```

## Chart.js Palette

```javascript
const chartColors = {
  primary: '#E5E7EB',     // Light gray
  secondary: '#9CA3AF',   // Medium gray
  tertiary: '#6EE7B7',    // Muted green (positive)
  quaternary: '#93C5FD',  // Muted blue (info)
  quinary: '#FCA5A5',     // Muted red (negative)
  senary: '#FCD34D',      // Muted yellow (warning),
};
```

## Pre-built component CSS

### Cover slide title — no gradient, just pure white with weight
```css
.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  color: #FFFFFF; letter-spacing: -0.02em;
}
```

### Part announcement card — subtle, refined
```css
.part-announcement {
  background: rgba(30, 41, 59, 0.95);
  border: 2px solid rgba(209, 213, 219, 0.25);
  border-radius: 24px; padding: 48px 64px; max-width: 1536px;
}
```

### Key metric card — clean borders, no color noise
```css
.key-metric-card {
  background: rgba(209, 213, 219, 0.06);
  border: 2px solid rgba(209, 213, 219, 0.2);
  border-radius: 16px; padding: 14px;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
}
.key-metric-value { font-size: 34px; font-weight: 900; color: #FFFFFF; margin-bottom: 6px; }
```

### Insight section — left-border with muted accent
```css
.insight-section {
  background: rgba(209, 213, 219, 0.04);
  border-left: 4px solid #9CA3AF;
  padding: 12px; border-radius: 6px;
}
```

### Grid panel hover — subtle elevation
```css
.grid-panel {
  transition: all 0.25s ease;
}
.grid-panel:hover {
  box-shadow: 0 8px 25px rgba(209, 213, 219, 0.08);
  border-color: rgba(209, 213, 219, 0.35);
}
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Executive Brief</h1>
      <h2 class="subtitle" style="color:#9CA3AF;">Strategic Review</h2>
      <div class="team-section" style="background:rgba(30,41,59,.9);border:2px solid rgba(209,213,219,.15);border-radius:24px;padding:24px;">
        <h3 class="team-title" style="color:#9CA3AF;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(209,213,219,.04);border:1px solid rgba(209,213,219,.15);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#E5E7EB;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#9CA3AF;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#64748B;">Date</div>
    </div>
  </div>
</div>
```
