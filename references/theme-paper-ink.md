# Theme: Paper & Ink

Classic academic. White background, dark text, single accent color for emphasis. Like a beautifully typeset paper — the content carries itself. Ideal for academic presentations, research talks, thesis defenses, or any context where you want the audience focused on substance.

## Key difference from dark themes

Light themes invert the surface hierarchy: the page background is light, cards use white or near-white with subtle shadows instead of semi-transparent dark panels, and text is dark. Borders are darker and more visible. Chart backgrounds are white.

## CSS Custom Properties

```css
:root {
  /* Accent — deep navy for authority */
  --accent: #1E40AF;
  --accent-light: #3B82F6;
  --accent-lighter: #60A5FA;
  --accent-dark: #1E3A8A;
  --accent-rgb: 30, 64, 175;

  /* Semantic */
  --success: #16A34A;
  --warning: #CA8A04;
  --danger: #DC2626;
  --info: #0891B2;

  /* Surfaces — INVERTED for light bg */
  --surface-card: rgba(255, 255, 255, 0.95);
  --surface-chart: rgba(248, 250, 252, 1);
  --border-card: rgba(30, 64, 175, 0.2);
  --border-chart: rgba(30, 64, 175, 0.1);
  --border-card-hover: rgba(30, 64, 175, 0.4);
  --bg-accent-tinted: rgba(30, 64, 175, 0.06);
  --bg-accent-tinted-strong: rgba(30, 64, 175, 0.1);

  /* Text — INVERTED for light bg */
  --text-primary: #1E293B;
  --text-emphasis: #0F172A;
  --text-accent: #1E40AF;
  --text-muted: #64748B;

  /* Foundation — LIGHT */
  --bg-dark: #F8FAFC;
  --bg-card: rgba(255, 255, 255, 0.95);
}
```

## Additional CSS overrides for light theme

These override the base CSS from SKILL.md. Apply these AFTER the base styles:

```css
body { background: #F8FAFC; color: #1E293B; }
.scale-wrapper { background: #F8FAFC; }

/* Cards get subtle shadow instead of semi-transparency */
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

/* Chart inner containers */
.chart-container, .canvas-wrap {
  background: rgba(248, 250, 252, 1);
  border-color: rgba(30, 64, 175, 0.1);
}

/* Indicators */
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }

/* Navigation buttons */
.nav-btn { background: var(--accent); color: #fff; }

/* Table styling for light bg */
.trade-table thead th { color: var(--accent); border-bottom-color: rgba(0, 0, 0, 0.08); }
.trade-table tbody td { border-bottom-color: rgba(0, 0, 0, 0.05); color: var(--text-primary); }

/* Insight left borders stay colored, but bg is lighter */
.insight-section { background: rgba(30, 64, 175, 0.04); }

/* Cover title — solid accent, no gradient (cleaner on light) */
.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  color: var(--accent); letter-spacing: -0.02em;
}

/* Subtitle */
.subtitle { color: var(--text-emphasis); }
```

## Chart.js configuration for light bg

```javascript
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { labels: { color: '#1E293B', font: { size: 14, weight: '600' } } }
  },
  scales: {
    x: { ticks: { color: '#64748B' }, grid: { color: 'rgba(0,0,0,0.06)' } },
    y: { ticks: { color: '#64748B' }, grid: { color: 'rgba(0,0,0,0.06)' } }
  }
};

const chartColors = {
  primary: '#1E40AF',     // Navy
  secondary: '#3B82F6',   // Blue
  tertiary: '#16A34A',    // Green
  quaternary: '#0891B2',  // Cyan
  quinary: '#DC2626',     // Red
  senary: '#CA8A04',      // Amber
};
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Research Title</h1>
      <h2 class="subtitle">Subtitle or Tagline</h2>
      <div class="team-section" style="background:rgba(255,255,255,.95);border:2px solid rgba(30,64,175,.15);border-radius:24px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.06);">
        <h3 class="team-title" style="color:#1E40AF;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(30,64,175,.04);border:1px solid rgba(30,64,175,.15);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#1E293B;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#1E40AF;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#64748B;">Date</div>
    </div>
  </div>
</div>
```
