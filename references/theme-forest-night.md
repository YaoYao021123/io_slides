# Theme: Forest Night

Growth-oriented, nature-inspired stability. The emerald accent feels grounded and reliable — like old-growth forest, not sapling green. Perfect for sustainability pitches, long-term strategy decks, or any presentation that needs to communicate steady, compounding value.

## CSS Custom Properties

```css
:root {
  /* Accent */
  --accent: #059669;
  --accent-light: #10B981;
  --accent-lighter: #34D399;
  --accent-dark: #047857;
  --accent-rgb: 5, 150, 105;

  /* Semantic */
  --success: #22C55E;
  --warning: #F59E0B;
  --danger: #EF4444;
  --info: #06B6D4;

  /* Surfaces */
  --surface-card: rgba(30, 41, 59, 0.9);
  --surface-chart: rgba(15, 23, 42, 0.5);
  --border-card: rgba(5, 150, 105, 0.3);
  --border-chart: rgba(5, 150, 105, 0.2);
  --border-card-hover: rgba(5, 150, 105, 0.5);
  --bg-accent-tinted: rgba(5, 150, 105, 0.1);
  --bg-accent-tinted-strong: rgba(5, 150, 105, 0.15);

  /* Text */
  --text-primary: #E5E7EB;
  --text-emphasis: #FFFFFF;
  --text-accent: #059669;
  --text-muted: #64748B;

  /* Foundation */
  --bg-dark: #000001;
  --bg-card: rgba(30, 41, 59, 0.9);
}
```

## Chart.js Palette

```javascript
const chartColors = {
  primary: '#059669',     // Emerald
  secondary: '#10B981',   // Light emerald
  tertiary: '#F59E0B',    // Amber (warm contrast)
  quaternary: '#06B6D4',  // Cyan (cool complement)
  quinary: '#EF4444',     // Red (danger/loss)
  senary: '#8B5CF6',      // Violet (occasional depth),
};
```

## Pre-built component CSS

### Cover slide title gradient
```css
.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  background: linear-gradient(135deg, #059669, #34D399);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
```

### Part announcement card
```css
.part-announcement {
  background: rgba(5, 150, 105, 0.9);
  border: 2px solid rgba(5, 150, 105, 0.3);
  border-radius: 24px; padding: 48px 64px; max-width: 1536px;
}
```

### Key metric card
```css
.key-metric-card {
  background: rgba(5, 150, 105, 0.15);
  border: 2px solid rgba(5, 150, 105, 0.4);
  border-radius: 16px; padding: 14px;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
}
.key-metric-value { font-size: 34px; font-weight: 900; color: #059669; margin-bottom: 6px; }
```

### Insight section (left-border style)
```css
.insight-section {
  background: rgba(5, 150, 105, 0.1);
  border-left: 4px solid #059669;
  padding: 12px; border-radius: 6px;
}
```

### Grid panel hover
```css
.grid-panel {
  transition: all 0.25s ease;
}
.grid-panel:hover {
  box-shadow: 0 8px 25px rgba(5, 150, 105, 0.15);
  border-color: rgba(5, 150, 105, 0.5);
}
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Growth Fund</h1>
      <h2 class="subtitle">Sustainable Value Creation</h2>
      <div class="team-section" style="background:rgba(30,41,59,.9);border:2px solid rgba(5,150,105,.3);border-radius:24px;padding:24px;">
        <h3 class="team-title" style="color:#059669;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(5,150,105,.1);border:1px solid rgba(5,150,105,.3);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#E5E7EB;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#059669;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#64748B;">Date</div>
    </div>
  </div>
</div>
```
