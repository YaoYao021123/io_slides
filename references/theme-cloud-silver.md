# Theme: Cloud Silver

Modern corporate. Light gray background with white cards, dark text, and a cool teal accent. Feels like a boardroom — polished, controlled, no-nonsense. Best for business reviews, quarterly updates, or any presentation to stakeholders who value clarity over flash.

## Key difference from dark themes

Light themes invert the surface hierarchy: the page background is light, cards use white or near-white with subtle shadows instead of semi-transparent dark panels, and text is dark. Borders are darker and more visible. Chart backgrounds are white.

## CSS Custom Properties

```css
:root {
  /* Accent — cool teal */
  --accent: #0F766E;
  --accent-light: #14B8A6;
  --accent-lighter: #2DD4BF;
  --accent-dark: #0D9488;
  --accent-rgb: 15, 118, 110;

  /* Semantic */
  --success: #16A34A;
  --warning: #D97706;
  --danger: #DC2626;
  --info: #0284C7;

  /* Surfaces — INVERTED for light bg */
  --surface-card: rgba(255, 255, 255, 0.95);
  --surface-chart: rgba(241, 245, 249, 1);
  --border-card: rgba(15, 118, 110, 0.2);
  --border-chart: rgba(15, 118, 110, 0.1);
  --border-card-hover: rgba(15, 118, 110, 0.35);
  --bg-accent-tinted: rgba(15, 118, 110, 0.06);
  --bg-accent-tinted-strong: rgba(15, 118, 110, 0.1);

  /* Text — INVERTED for light bg */
  --text-primary: #1E293B;
  --text-emphasis: #0F172A;
  --text-accent: #0F766E;
  --text-muted: #64748B;

  /* Foundation — LIGHT */
  --bg-dark: #F1F5F9;
  --bg-card: rgba(255, 255, 255, 0.95);
}
```

## Additional CSS overrides for light theme

```css
body { background: #F1F5F9; color: #1E293B; }
.scale-wrapper { background: #F1F5F9; }

.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.chart-container, .canvas-wrap {
  background: rgba(241, 245, 249, 1);
  border-color: rgba(15, 118, 110, 0.1);
}

.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
.nav-btn { background: var(--accent); color: #fff; }

.trade-table thead th { color: var(--accent); border-bottom-color: rgba(0, 0, 0, 0.08); }
.trade-table tbody td { border-bottom-color: rgba(0, 0, 0, 0.05); color: var(--text-primary); }

.insight-section { background: rgba(15, 118, 110, 0.04); }

.title {
  font-size: 112px; font-weight: 900; margin-bottom: 16px;
  background: linear-gradient(135deg, #0F766E, #2DD4BF);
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
    legend: { labels: { color: '#1E293B', font: { size: 14, weight: '600' } } }
  },
  scales: {
    x: { ticks: { color: '#64748B' }, grid: { color: 'rgba(0,0,0,0.06)' } },
    y: { ticks: { color: '#64748B' }, grid: { color: 'rgba(0,0,0,0.06)' } }
  }
};

const chartColors = {
  primary: '#0F766E',     // Teal
  secondary: '#14B8A6',   // Light teal
  tertiary: '#16A34A',    // Green
  quaternary: '#0284C7',  // Sky
  quinary: '#DC2626',     // Red
  senary: '#D97706',      // Amber
};
```

## Sample cover slide

```html
<div class="slide cover-slide active" id="slide1">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Quarterly Review</h1>
      <h2 class="subtitle">Q3 2025 Business Update</h2>
      <div class="team-section" style="background:rgba(255,255,255,.95);border:2px solid rgba(15,118,110,.15);border-radius:24px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.06);">
        <h3 class="team-title" style="color:#0F766E;">TEAM MEMBERS</h3>
        <div class="team-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;">
          <div class="team-member" style="background:rgba(15,118,110,.04);border:1px solid rgba(15,118,110,.15);border-radius:16px;padding:24px 16px;">
            <div class="member-name" style="font-weight:700;color:#1E293B;font-size:28px;">Name</div>
            <div class="member-role" style="font-size:24px;color:#0F766E;font-weight:600;">Role</div>
          </div>
        </div>
      </div>
      <div class="date" style="font-size:28px;color:#64748B;">Date</div>
    </div>
  </div>
</div>
```
