# Theme: Warm Sand

Warm, approachable, professional. Cream/warm white background with dark brown text and a terracotta accent. Like a well-lit cafe meeting — serious but not stiff. Great for team presentations, creative pitches, or anything that needs a human touch.

## Key difference from dark themes

Light themes invert the surface hierarchy: the page background is light, cards use white or near-white with subtle shadows instead of semi-transparent dark panels, and text is dark. Borders are darker and more visible. Chart backgrounds are white.

## CSS Custom Properties

```css
:root {
  /* Accent — terracotta/warm copper */
  --accent: #C2410C;
  --accent-light: #EA580C;
  --accent-lighter: #FB923C;
  --accent-dark: #9A3412;
  --accent-rgb: 194, 65, 12;

  /* Semantic */
  --success: #15803D;
  --warning: #A16207;
  --danger: #B91C1C;
  --info: #0369A1;

  /* Surfaces — INVERTED for light bg */
  --surface-card: rgba(255, 255, 255, 0.95);
  --surface-chart: rgba(254, 252, 247, 1);
  --border-card: rgba(194, 65, 12, 0.2);
  --border-chart: rgba(194, 65, 12, 0.1);
  --border-card-hover: rgba(194, 65, 12, 0.35);
  --bg-accent-tinted: rgba(194, 65, 12, 0.05);
  --bg-accent-tinted-strong: rgba(194, 65, 12, 0.08);

  /* Text — INVERTED for light bg, warm-tinted */
  --text-primary: #292524;
  --text-emphasis: #1C1917;
  --text-accent: #C2410C;
  --text-muted: #78716C;

  /* Foundation — WARM LIGHT */
  --bg-dark: #FEFCF7;
  --bg-card: rgba(255, 255, 255, 0.95);
}
```

## Additional CSS overrides for light theme

```css
body { background: #FEFCF7; color: #292524; }
.scale-wrapper { background: #FEFCF7; }

.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.chart-container, .canvas-wrap {
  background: rgba(254, 252, 247, 1);
  border-color: rgba(194, 65, 12, 0.1);
}

.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
.nav-btn { background: var(--accent); color: #fff; }

.trade-table thead th { color: var(--accent); border-bottom-color: rgba(0, 0, 0, 0.08); }
.trade-table tbody td { border-bottom-color: rgba(0, 0, 0, 0.05); color: var(--text-primary); }

.insight-section { background: rgba(194, 65, 12, 0.04); }

.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  background: linear-gradient(135deg, #C2410C, #FB923C);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}

.subtitle { color: var(--text-emphasis); }
```

## Chart.js configuration for light bg

```javascript
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { labels: { color: '#292524', font: { size: 14, weight: '600' } } }
  },
  scales: {
    x: { ticks: { color: '#78716C' }, grid: { color: 'rgba(0,0,0,0.05)' } },
    y: { ticks: { color: '#78716C' }, grid: { color: 'rgba(0,0,0,0.05)' } }
  }
};

const chartColors = {
  primary: '#C2410C',     // Terracotta
  secondary: '#EA580C',   // Orange
  tertiary: '#15803D',    // Green
  quaternary: '#0369A1',  // Blue
  quinary: '#B91C1C',     // Red
  senary: '#A16207',      // Amber/brown
};
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Project Title</h1>
      <h2 class="subtitle">Warm & Professional Subtitle</h2>
      <div class="team-section" style="background:rgba(255,255,255,.95);border:2px solid rgba(194,65,12,.15);border-radius:24px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.06);">
        <h3 class="team-title" style="color:#C2410C;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(194,65,12,.04);border:1px solid rgba(194,65,12,.15);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#292524;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#C2410C;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#78716C;">Date</div>
    </div>
  </div>
</div>
```
