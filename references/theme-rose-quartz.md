# Theme: Rose Quartz

Bold energy, modern confidence. The rose accent cuts through dark backgrounds with unmistakable presence. Ideal for disruptive narratives, product launches, or any presentation that wants to be remembered. It says "we're not playing it safe" without sacrificing readability.

## CSS Custom Properties

```css
:root {
  /* Accent */
  --accent: #E11D48;
  --accent-light: #F43F5E;
  --accent-lighter: #FB7185;
  --accent-dark: #BE123C;
  --accent-rgb: 225, 29, 72;

  /* Semantic */
  --success: #22C55E;
  --warning: #F59E0B;
  --danger: #EF4444;
  --info: #06B6D4;

  /* Surfaces */
  --surface-card: rgba(30, 41, 59, 0.9);
  --surface-chart: rgba(15, 23, 42, 0.5);
  --border-card: rgba(225, 29, 72, 0.3);
  --border-chart: rgba(225, 29, 72, 0.2);
  --border-card-hover: rgba(225, 29, 72, 0.5);
  --bg-accent-tinted: rgba(225, 29, 72, 0.1);
  --bg-accent-tinted-strong: rgba(225, 29, 72, 0.15);

  /* Text */
  --text-primary: #E5E7EB;
  --text-emphasis: #FFFFFF;
  --text-accent: #E11D48;
  --text-muted: #64748B;

  /* Foundation */
  --bg-dark: #000001;
  --bg-card: rgba(30, 41, 59, 0.9);
}
```

## Chart.js Palette

```javascript
const chartColors = {
  primary: '#E11D48',     // Rose
  secondary: '#F43F5E',   // Light rose
  tertiary: '#F59E0B',    // Amber (warm contrast)
  quaternary: '#06B6D4',  // Cyan (cool contrast)
  quinary: '#22C55E',     // Green (positive)
  senary: '#8B5CF6',      // Violet (depth),
};
```

## Pre-built component CSS

### Cover slide title gradient
```css
.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  background: linear-gradient(135deg, #E11D48, #FB7185);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
```

### Part announcement card
```css
.part-announcement {
  background: rgba(225, 29, 72, 0.9);
  border: 2px solid rgba(225, 29, 72, 0.3);
  border-radius: 24px; padding: 48px 64px; max-width: 1536px;
}
```

### Key metric card
```css
.key-metric-card {
  background: rgba(225, 29, 72, 0.15);
  border: 2px solid rgba(225, 29, 72, 0.4);
  border-radius: 16px; padding: 14px;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
}
.key-metric-value { font-size: 34px; font-weight: 900; color: #E11D48; margin-bottom: 6px; }
```

### Insight section (left-border style)
```css
.insight-section {
  background: rgba(225, 29, 72, 0.1);
  border-left: 4px solid #E11D48;
  padding: 12px; border-radius: 6px;
}
```

### Grid panel hover
```css
.grid-panel {
  transition: all 0.25s ease;
}
.grid-panel:hover {
  box-shadow: 0 8px 25px rgba(225, 29, 72, 0.15);
  border-color: rgba(225, 29, 72, 0.5);
}
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Brand Name</h1>
      <h2 class="subtitle">Disrupting the Status Quo</h2>
      <div class="team-section" style="background:rgba(30,41,59,.9);border:2px solid rgba(225,29,72,.3);border-radius:24px;padding:24px;">
        <h3 class="team-title" style="color:#E11D48;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(225,29,72,.1);border:1px solid rgba(225,29,72,.3);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#E5E7EB;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#E11D48;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#64748B;">Date</div>
    </div>
  </div>
</div>
```
