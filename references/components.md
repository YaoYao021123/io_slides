# Complete Slide Patterns

Copy-paste-ready HTML blocks for each slide pattern. Every block includes the full `<div class="slide">` wrapper so you can insert it directly into the skeleton. For patterns with charts, the Chart.js init function and `showSlide()` wiring are included.

## Table of Contents

1. [Cover Slide](#1-cover-slide)
2. [Part Divider](#2-part-divider)
3. [Chart + Metrics (70/30)](#3-chart--metrics-7030)
4. [Two-Panel Analysis](#4-two-panel-analysis)
5. [Reason Cards + Sidebar](#5-reason-cards--sidebar)
6. [Asymmetric Grid](#6-asymmetric-grid)
7. [Three-Column Comparison](#7-three-column-comparison)
8. [Timeline / Roadmap](#8-timeline--roadmap)
9. [Quote / Statement](#9-quote--statement)
10. [Process / Steps](#10-process--steps)
11. [Big Stat / Key Number](#11-big-stat--key-number)
12. [Image + Text (Split)](#12-image--text-split)
13. [Before / After (Problem / Solution)](#13-before--after-problem--solution)
14. [Agenda / Table of Contents](#14-agenda--table-of-contents)
15. [Icon Grid](#15-icon-grid)
16. [Closing / CTA](#16-closing--cta)
17. [Comparison Table](#17-comparison-table)
18. [Matrix / 2x2 Grid](#18-matrix--2x2-grid)

---

## 1. Cover Slide

```html
<!-- SLIDE: Cover -->
<div class="slide cover-slide" id="slideN">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Presentation Title</h1>
      <h2 class="subtitle">Subtitle Goes Here</h2>
      <div class="team-section">
        <h3 class="team-title">TEAM MEMBERS</h3>
        <div class="team-grid" style="grid-template-columns:repeat(N,1fr);">
          <div class="team-member">
            <div class="member-name">Name 1</div>
            <div class="member-role">Role 1</div>
          </div>
          <div class="team-member">
            <div class="member-name">Name 2</div>
            <div class="member-role">Role 2</div>
          </div>
          <!-- Repeat team-member for each person. Change repeat(N) to match count. -->
        </div>
      </div>
      <div class="date">Month Year</div>
    </div>
  </div>
</div>
```

No JS required.

### Academic Variant: `cover-no-date`

Use this when the deck is course-oriented, academic, or research-heavy and the default cover feels too much like a team pitch. Keep the pattern name as `cover`, but trim the optional date/team/logo blocks unless they materially help the audience.

```html
<!-- SLIDE: Cover (Academic Variant: cover-no-date) -->
<div class="slide cover-slide" id="slideN">
  <div class="safe-viewport">
    <div class="content-wrapper">
      <h1 class="title">Policy Evaluation of HKUCoin</h1>
      <h2 class="subtitle">Mechanism, Risks, and Implementation Implications</h2>
      <div class="team-section" style="max-width:1280px;">
        <h3 class="team-title">Research Focus</h3>
        <div style="font-size:28px;line-height:1.6;color:var(--text-primary);">
          Final project for an academic audience. Remove date, logo, and speaker-role clutter unless required.
        </div>
      </div>
    </div>
  </div>
</div>
```

Budget guidance:

- Title: ideally 8-16 words, avoid multi-line overflow
- Subtitle: 1-2 compact lines
- Team/date/logo: optional, not mandatory
- If the cover still feels crowded after 2 edits, remove metadata before shrinking typography

---

## 2. Part Divider

```html
<!-- SLIDE: Part Divider -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="content-wrapper center-abs">
      <div class="part-announcement">
        <div class="part-number">Part X</div>
        <div class="part-title">Section Title</div>
        <div class="speaker-info">Speaker: Name</div>
      </div>
    </div>
  </div>
</div>
```

No JS required.

---

## 3. Chart + Metrics (70/30)

```html
<!-- SLIDE: Chart + Metrics -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Slide Title</h1>
      <div style="display:grid;grid-template-columns:7fr 3fr;gap:24px;width:100%;flex:1;min-height:0;">
        <!-- Left: Chart -->
        <div class="chart-area">
          <div class="chart-title">Chart Title</div>
          <div class="chart-container">
            <canvas id="chartN"></canvas>
          </div>
        </div>
        <!-- Right: Key Metrics -->
        <div style="display:grid;grid-template-rows:repeat(3,1fr);gap:16px;">
          <div class="key-metric-card">
            <div class="key-metric-value">+238%</div>
            <div class="key-metric-label">Metric 1</div>
          </div>
          <div class="key-metric-card">
            <div class="key-metric-value">4.69</div>
            <div class="key-metric-label">Metric 2</div>
          </div>
          <div class="key-metric-card">
            <div class="key-metric-value">+91%</div>
            <div class="key-metric-label">Metric 3</div>
          </div>
        </div>
      </div>
      <!-- Bottom: Secondary Metrics Row -->
      <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;width:100%;margin-top:20px;">
        <div class="grid-panel" style="padding:18px;text-align:center;">
          <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">3.07</div>
          <div style="color:var(--text-muted);font-size:20px;">Metric Label</div>
        </div>
        <div class="grid-panel" style="padding:18px;text-align:center;">
          <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">18.2%</div>
          <div style="color:var(--text-muted);font-size:20px;">Metric Label</div>
        </div>
        <div class="grid-panel" style="padding:18px;text-align:center;">
          <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">-12.3%</div>
          <div style="color:var(--text-muted);font-size:20px;">Metric Label</div>
        </div>
        <div class="grid-panel" style="padding:18px;text-align:center;">
          <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">1.52</div>
          <div style="color:var(--text-muted);font-size:20px;">Metric Label</div>
        </div>
      </div>
    </div>
  </div>
</div>
```

Required JS (add to `<script>` section):
```javascript
if (currentSlide === N && !window.__chartNInited) {
  setTimeout(initChartN, 100);
  window.__chartNInited = true;
}

function initChartN() {
  const ctx = document.getElementById('chartN');
  if (!ctx) return;
  const cs = getComputedStyle(document.documentElement);
  const accent = cs.getPropertyValue('--accent').trim();
  const muted = cs.getPropertyValue('--text-muted').trim();
  new Chart(ctx, {
    type: 'line',  // or 'bar', 'doughnut', etc.
    data: {
      labels: ['Label1', 'Label2', 'Label3', 'Label4'],
      datasets: [{
        label: 'Dataset Name',
        data: [10, 20, 15, 25],
        borderColor: accent,
        backgroundColor: accent + '20',
        fill: true, tension: 0.4, borderWidth: 3,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { labels: { color: cs.getPropertyValue('--text-primary').trim() } } },
      scales: {
        x: { ticks: { color: muted }, grid: { color: 'rgba(255,255,255,.06)' } },
        y: { ticks: { color: muted }, grid: { color: 'rgba(255,255,255,.06)' } }
      }
    }
  });
}
```

For light palettes, change grid colors to `'rgba(0,0,0,.06)'`.

---

## 4. Two-Panel Analysis

```html
<!-- SLIDE: Two-Panel -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Comparative Analysis</h1>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;width:100%;flex:1;min-height:0;">
        <!-- Left Panel -->
        <div class="grid-panel">
          <h3 style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:15px;">Panel A Title</h3>
          <div style="flex:1;background:var(--surface-chart);border:1px solid var(--border-chart);border-radius:12px;padding:15px;margin-bottom:15px;min-height:200px;">
            <canvas id="chartNA"></canvas>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:8px;padding:15px;">
            <div style="font-size:20px;color:var(--text-primary);line-height:1.5;"><strong>Key Insight:</strong> Detail here</div>
          </div>
        </div>
        <!-- Right Panel -->
        <div class="grid-panel">
          <h3 style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:15px;">Panel B Title</h3>
          <div style="flex:1;background:var(--surface-chart);border:1px solid var(--border-chart);border-radius:12px;padding:15px;margin-bottom:15px;min-height:200px;">
            <canvas id="chartNB"></canvas>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:8px;padding:15px;">
            <div style="font-size:20px;color:var(--text-primary);line-height:1.5;"><strong>Key Insight:</strong> Detail here</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

Required JS — two chart inits, same pattern as Chart + Metrics. Wire both in `showSlide()`:
```javascript
if (currentSlide === N && !window.__chartNInited) {
  setTimeout(() => { initChartNA(); initChartNB(); }, 100);
  window.__chartNInited = true;
}
```

### Academic Variant: `analysis-4-card-academic`

Keep the base pattern family for analysis/comparison slides, but use this variant when you need repeated evidence cards instead of a sales-style left/right argument. It works well for literature review, policy comparison, empirical findings, and multi-factor interpretation.

```html
<!-- SLIDE: Two-Panel Analysis (Academic Variant: analysis-4-card-academic) -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Four Evidence Streams Point in the Same Direction</h1>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;width:100%;flex:1;min-height:0;">
        <div class="grid-panel">
          <h3 style="font-size:24px;font-weight:800;color:var(--accent);margin-bottom:12px;">Mechanism</h3>
          <div style="font-size:20px;line-height:1.55;color:var(--text-primary);">Summarize the first analytical pillar in 2-3 short sentences.</div>
        </div>
        <div class="grid-panel">
          <h3 style="font-size:24px;font-weight:800;color:var(--accent);margin-bottom:12px;">Evidence</h3>
          <div style="font-size:20px;line-height:1.55;color:var(--text-primary);">Use one compact chart, table excerpt, or statistic block.</div>
        </div>
        <div class="grid-panel">
          <h3 style="font-size:24px;font-weight:800;color:var(--accent);margin-bottom:12px;">Constraint</h3>
          <div style="font-size:20px;line-height:1.55;color:var(--text-primary);">State the limiting condition instead of hiding caveats in footnotes.</div>
        </div>
        <div class="grid-panel">
          <h3 style="font-size:24px;font-weight:800;color:var(--accent);margin-bottom:12px;">Implication</h3>
          <div style="font-size:20px;line-height:1.55;color:var(--text-primary);">End with one consequence the audience should carry into the next slide.</div>
        </div>
      </div>
    </div>
  </div>
</div>
```

Budget guidance:

- 4 cards max on one page
- Card title: 1 line preferred, 2 lines max
- Card body: 45-70 words equivalent per card
- If cards need repeated width/padding fixes, switch to a wider asymmetric layout instead of shrinking all text

---

## 5. Reason Cards + Sidebar

```html
<!-- SLIDE: Reason Cards + Sidebar -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Why This Approach</h1>
      <div style="display:grid;grid-template-columns:3fr 2fr;gap:30px;width:100%;flex:1;min-height:0;">
        <!-- Left: Reason Cards (2-5 cards) -->
        <div style="display:flex;flex-direction:column;gap:16px;">
          <div class="grid-panel">
            <div style="display:flex;align-items:center;margin-bottom:12px;">
              <div style="width:36px;height:36px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:12px;display:flex;align-items:center;justify-content:center;margin-right:15px;flex-shrink:0;">
                <span style="font-size:24px;font-weight:900;color:white;">1</span>
              </div>
              <h3 style="font-size:24px;font-weight:700;color:var(--accent);margin:0;">Reason Title</h3>
            </div>
            <div style="font-size:20px;color:var(--text-primary);line-height:1.6;">Explanation text.</div>
          </div>
          <div class="grid-panel">
            <div style="display:flex;align-items:center;margin-bottom:12px;">
              <div style="width:36px;height:36px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:12px;display:flex;align-items:center;justify-content:center;margin-right:15px;flex-shrink:0;">
                <span style="font-size:24px;font-weight:900;color:white;">2</span>
              </div>
              <h3 style="font-size:24px;font-weight:700;color:var(--accent);margin:0;">Reason Title</h3>
            </div>
            <div style="font-size:20px;color:var(--text-primary);line-height:1.6;">Explanation text.</div>
          </div>
          <div class="grid-panel">
            <div style="display:flex;align-items:center;margin-bottom:12px;">
              <div style="width:36px;height:36px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:12px;display:flex;align-items:center;justify-content:center;margin-right:15px;flex-shrink:0;">
                <span style="font-size:24px;font-weight:900;color:white;">3</span>
              </div>
              <h3 style="font-size:24px;font-weight:700;color:var(--accent);margin:0;">Reason Title</h3>
            </div>
            <div style="font-size:20px;color:var(--text-primary);line-height:1.6;">Explanation text.</div>
          </div>
        </div>
        <!-- Right: Sidebar -->
        <div class="grid-panel" style="border-color:rgba(var(--accent-rgb),.3);">
          <h3 style="font-size:28px;font-weight:700;color:var(--accent);margin:0 0 20px;">Summary Title</h3>
          <div style="flex:1;display:flex;flex-direction:column;gap:12px;">
            <div style="background:var(--bg-accent-tinted);border-left:4px solid var(--accent);padding:15px;border-radius:8px;">
              <div style="font-size:22px;font-weight:600;color:var(--accent);margin-bottom:6px;">Point 1</div>
              <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Detail text.</div>
            </div>
            <div style="background:var(--bg-accent-tinted);border-left:4px solid var(--accent);padding:15px;border-radius:8px;">
              <div style="font-size:22px;font-weight:600;color:var(--accent);margin-bottom:6px;">Point 2</div>
              <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Detail text.</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required (no charts). Adjust `grid-template-columns:3fr 2fr` to `4fr 2fr` or `5fr 2fr` for more reason cards.

---

## 6. Asymmetric Grid

```html
<!-- SLIDE: Asymmetric Grid -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Detailed Analysis</h1>
      <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;grid-template-areas:'areaA areaB' 'areaC areaB';gap:28px;width:100%;flex:1;min-height:0;">
        <section style="grid-area:areaA;" class="grid-panel">
          <h3 style="font-size:22px;font-weight:800;color:var(--accent-light);margin-bottom:10px;">Top Left</h3>
          <div style="flex:1;background:var(--surface-chart);border:1px solid var(--border-chart);border-radius:12px;padding:12px;min-height:140px;">
            <canvas id="chartNA"></canvas>
          </div>
        </section>
        <section style="grid-area:areaC;" class="grid-panel">
          <h3 style="font-size:22px;font-weight:800;color:var(--accent-light);margin-bottom:10px;">Bottom Left</h3>
          <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Content here.</div>
        </section>
        <section style="grid-area:areaB;" class="grid-panel">
          <h3 style="font-size:22px;font-weight:800;color:var(--accent-light);margin-bottom:10px;">Right Panel (full height)</h3>
          <div style="flex:1;display:flex;flex-direction:column;gap:12px;">
            <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Content spans both rows.</div>
          </div>
        </section>
      </div>
    </div>
  </div>
</div>
```

Required JS — chart init for `chartNA` (same pattern as Chart + Metrics).

---

## 7. Three-Column Comparison

```html
<!-- SLIDE: Three-Column Comparison -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Comparison Title</h1>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px;width:100%;flex:1;min-height:0;">
        <!-- Column 1 -->
        <div class="grid-panel" style="border-top:4px solid var(--accent);">
          <h3 style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:12px;text-align:center;">Column 1</h3>
          <div style="font-size:20px;color:var(--text-primary);line-height:1.6;flex:1;">
            <p style="margin-bottom:12px;">Content point.</p>
            <p style="margin-bottom:12px;">Content point.</p>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:8px;padding:12px;text-align:center;">
            <div style="font-size:28px;font-weight:900;color:var(--accent);">Key Value</div>
          </div>
        </div>
        <!-- Column 2 -->
        <div class="grid-panel" style="border-top:4px solid var(--accent-light);">
          <h3 style="font-size:24px;font-weight:700;color:var(--accent-light);margin-bottom:12px;text-align:center;">Column 2</h3>
          <div style="font-size:20px;color:var(--text-primary);line-height:1.6;flex:1;">
            <p style="margin-bottom:12px;">Content point.</p>
            <p style="margin-bottom:12px;">Content point.</p>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:8px;padding:12px;text-align:center;">
            <div style="font-size:28px;font-weight:900;color:var(--accent);">Key Value</div>
          </div>
        </div>
        <!-- Column 3 -->
        <div class="grid-panel" style="border-top:4px solid var(--success);">
          <h3 style="font-size:24px;font-weight:700;color:var(--success);margin-bottom:12px;text-align:center;">Column 3</h3>
          <div style="font-size:20px;color:var(--text-primary);line-height:1.6;flex:1;">
            <p style="margin-bottom:12px;">Content point.</p>
            <p style="margin-bottom:12px;">Content point.</p>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:8px;padding:12px;text-align:center;">
            <div style="font-size:28px;font-weight:900;color:var(--accent);">Key Value</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required. For 4 columns change `repeat(3,1fr)` to `repeat(4,1fr)` and add another column.

---

## 8. Timeline / Roadmap

Horizontal or vertical timeline showing progression. Each node has a date, label, and brief description. Good for project phases, company milestones, or strategic roadmaps.

```html
<!-- SLIDE: Timeline -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Project Timeline</h1>
      <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:0;position:relative;padding:20px 0;">
        <!-- Timeline line -->
        <div style="position:absolute;left:50%;top:40px;bottom:40px;width:4px;background:var(--accent);border-radius:2px;transform:translateX(-50%);"></div>
        <!-- Timeline items -->
        <div style="display:flex;align-items:center;margin-bottom:36px;position:relative;">
          <div style="width:48%;text-align:right;padding-right:40px;">
            <div style="font-size:22px;font-weight:700;color:var(--accent);">2024 Q1</div>
            <div style="font-size:20px;color:var(--text-primary);margin-top:6px;">Phase description text</div>
          </div>
          <div style="width:36px;height:36px;border-radius:50%;background:var(--accent);border:4px solid var(--bg-dark);position:absolute;left:50%;transform:translateX(-50%);z-index:2;flex-shrink:0;"></div>
          <div style="width:48%;padding-left:40px;"></div>
        </div>
        <div style="display:flex;align-items:center;margin-bottom:36px;position:relative;">
          <div style="width:48%;padding-right:40px;"></div>
          <div style="width:36px;height:36px;border-radius:50%;background:var(--accent-light);border:4px solid var(--bg-dark);position:absolute;left:50%;transform:translateX(-50%);z-index:2;flex-shrink:0;"></div>
          <div style="width:48%;text-align:left;padding-left:40px;">
            <div style="font-size:22px;font-weight:700;color:var(--accent-light);">2024 Q2</div>
            <div style="font-size:20px;color:var(--text-primary);margin-top:6px;">Phase description text</div>
          </div>
        </div>
        <div style="display:flex;align-items:center;margin-bottom:36px;position:relative;">
          <div style="width:48%;text-align:right;padding-right:40px;">
            <div style="font-size:22px;font-weight:700;color:var(--accent);">2024 Q3</div>
            <div style="font-size:20px;color:var(--text-primary);margin-top:6px;">Phase description text</div>
          </div>
          <div style="width:36px;height:36px;border-radius:50%;background:var(--accent);border:4px solid var(--bg-dark);position:absolute;left:50%;transform:translateX(-50%);z-index:2;flex-shrink:0;"></div>
          <div style="width:48%;padding-left:40px;"></div>
        </div>
        <div style="display:flex;align-items:center;position:relative;">
          <div style="width:48%;padding-right:40px;"></div>
          <div style="width:36px;height:36px;border-radius:50%;background:var(--accent-lighter);border:4px solid var(--bg-dark);position:absolute;left:50%;transform:translateX(-50%);z-index:2;flex-shrink:0;"></div>
          <div style="width:48%;text-align:left;padding-left:40px;">
            <div style="font-size:22px;font-weight:700;color:var(--accent-lighter);">2024 Q4</div>
            <div style="font-size:20px;color:var(--text-primary);margin-top:6px;">Phase description text</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required. For horizontal timeline, switch to `flex-direction:row` and make the line horizontal.

---

## 9. Quote / Statement

A single powerful quote or statement, centered with large typography. Used for key takeaways, vision statements, or memorable closing thoughts.

```html
<!-- SLIDE: Quote -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="content-wrapper center-abs" style="max-width:1400px;">
      <div style="font-size:120px;color:var(--accent);line-height:0.8;font-weight:900;opacity:.3;">"</div>
      <div style="font-size:42px;font-weight:700;color:var(--text-emphasis);line-height:1.4;text-align:center;margin:-30px 60px 30px;">
        The key statement or quote goes here. Make it memorable.
      </div>
      <div style="font-size:120px;color:var(--accent);line-height:0.8;font-weight:900;opacity:.3;transform:scaleX(-1);">"</div>
      <div style="margin-top:20px;font-size:24px;color:var(--text-muted);">-- Attribution / Source</div>
    </div>
  </div>
</div>
```

No JS required.

---

## 10. Process / Steps

A horizontal flow of numbered steps with icons and descriptions. Good for methodology, workflow, or process explanation.

```html
<!-- SLIDE: Process Steps -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Investment Process</h1>
      <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;width:100%;flex:1;align-content:center;">
        <!-- Step 1 -->
        <div class="grid-panel" style="text-align:center;position:relative;">
          <div style="width:56px;height:56px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 16px;">
            <span style="font-size:28px;font-weight:900;color:white;">1</span>
          </div>
          <div style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:10px;">Step Title</div>
          <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Step description explaining this phase.</div>
          <div style="position:absolute;right:-16px;top:28px;font-size:24px;color:var(--accent);opacity:.4;">&#9654;</div>
        </div>
        <!-- Step 2 -->
        <div class="grid-panel" style="text-align:center;position:relative;">
          <div style="width:56px;height:56px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 16px;">
            <span style="font-size:28px;font-weight:900;color:white;">2</span>
          </div>
          <div style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:10px;">Step Title</div>
          <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Step description explaining this phase.</div>
          <div style="position:absolute;right:-16px;top:28px;font-size:24px;color:var(--accent);opacity:.4;">&#9654;</div>
        </div>
        <!-- Step 3 -->
        <div class="grid-panel" style="text-align:center;position:relative;">
          <div style="width:56px;height:56px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 16px;">
            <span style="font-size:28px;font-weight:900;color:white;">3</span>
          </div>
          <div style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:10px;">Step Title</div>
          <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Step description explaining this phase.</div>
          <div style="position:absolute;right:-16px;top:28px;font-size:24px;color:var(--accent);opacity:.4;">&#9654;</div>
        </div>
        <!-- Step 4 (no arrow) -->
        <div class="grid-panel" style="text-align:center;">
          <div style="width:56px;height:56px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 16px;">
            <span style="font-size:28px;font-weight:900;color:white;">4</span>
          </div>
          <div style="font-size:24px;font-weight:700;color:var(--accent);margin-bottom:10px;">Step Title</div>
          <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Step description explaining this phase.</div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required. For 3 steps use `repeat(3,1fr)`, for 5 steps use `repeat(5,1fr)`. Remove arrows on last step.

---

## 11. Big Stat / Key Number

One dramatic number centered on screen with supporting context. Used for impact moments — revenue, growth rate, user count, etc.

```html
<!-- SLIDE: Big Stat -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="content-wrapper center-abs" style="max-width:1200px;">
      <div style="font-size:180px;font-weight:900;line-height:1;background:linear-gradient(135deg,var(--accent),var(--accent-lighter));-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:16px;">
        238%
      </div>
      <div style="font-size:36px;font-weight:700;color:var(--text-emphasis);margin-bottom:24px;">Annual Return vs Benchmark</div>
      <div style="display:flex;gap:24px;justify-content:center;">
        <div style="background:var(--bg-accent-tinted);border:1px solid var(--border-card);border-radius:12px;padding:16px 28px;text-align:center;">
          <div style="font-size:28px;font-weight:900;color:var(--accent);">4.69</div>
          <div style="font-size:16px;color:var(--text-muted);">Sharpe Ratio</div>
        </div>
        <div style="background:var(--bg-accent-tinted);border:1px solid var(--border-card);border-radius:12px;padding:16px 28px;text-align:center;">
          <div style="font-size:28px;font-weight:900;color:var(--accent);">+91%</div>
          <div style="font-size:16px;color:var(--text-muted);">Alpha</div>
        </div>
        <div style="background:var(--bg-accent-tinted);border:1px solid var(--border-card);border-radius:12px;padding:16px 28px;text-align:center;">
          <div style="font-size:28px;font-weight:900;color:var(--accent);">3.07</div>
          <div style="font-size:16px;color:var(--text-muted);">Beta</div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required.

---

## 12. Image + Text (Split)

Half-image, half-text layout. The image fills one side, text content occupies the other. Good for product showcases, case studies, or visual explanations.

```html
<!-- SLIDE: Image + Text Split -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport" style="padding:0;">
    <div style="display:grid;grid-template-columns:1fr 1fr;width:100%;height:100%;">
      <!-- Left: Image -->
      <div style="background:var(--surface-card);display:flex;align-items:center;justify-content:center;padding:40px;overflow:hidden;">
        <img src="[IMAGE_BASE64_OR_URL]" alt="Description" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:12px;">
        <!-- Or use a placeholder if no image: -->
        <!-- <div style="font-size:24px;color:var(--text-muted);">[Image Placeholder]</div> -->
      </div>
      <!-- Right: Text -->
      <div style="padding:60px 50px;display:flex;flex-direction:column;justify-content:center;">
        <h2 style="font-size:40px;font-weight:900;color:var(--accent);margin-bottom:24px;">Section Title</h2>
        <div style="font-size:22px;color:var(--text-primary);line-height:1.6;margin-bottom:24px;">
          Body text describing the image content and key points.
        </div>
        <div style="display:flex;flex-direction:column;gap:12px;">
          <div style="background:var(--bg-accent-tinted);border-left:4px solid var(--accent);padding:14px 18px;border-radius:6px;">
            <div style="font-size:20px;color:var(--text-primary);"><strong>Key Point 1:</strong> Supporting detail</div>
          </div>
          <div style="background:var(--bg-accent-tinted);border-left:4px solid var(--accent);padding:14px 18px;border-radius:6px;">
            <div style="font-size:20px;color:var(--text-primary);"><strong>Key Point 2:</strong> Supporting detail</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required. Swap columns for image-right layout. For 60/40 split use `3fr 2fr`.

---

## 13. Before / After (Problem / Solution)

Two contrasting panels side by side. Left shows the problem (red-tinted), right shows the solution (green-tinted). Great for pitching change.

```html
<!-- SLIDE: Before / After -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Problem vs Solution</h1>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;width:100%;flex:1;min-height:0;">
        <!-- Problem Panel -->
        <div class="grid-panel" style="border-color:rgba(239,68,68,.3);border-top:5px solid var(--danger);">
          <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px;">
            <div style="width:40px;height:40px;background:rgba(239,68,68,.15);border-radius:10px;display:flex;align-items:center;justify-content:center;">
              <span style="font-size:22px;font-weight:900;color:var(--danger);">!</span>
            </div>
            <h3 style="font-size:28px;font-weight:700;color:var(--danger);margin:0;">Problem</h3>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:14px;">
            <div style="background:rgba(239,68,68,.06);border-left:3px solid var(--danger);padding:14px;border-radius:6px;">
              <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Issue description one</div>
            </div>
            <div style="background:rgba(239,68,68,.06);border-left:3px solid var(--danger);padding:14px;border-radius:6px;">
              <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Issue description two</div>
            </div>
            <div style="background:rgba(239,68,68,.06);border-left:3px solid var(--danger);padding:14px;border-radius:6px;">
              <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Issue description three</div>
            </div>
          </div>
        </div>
        <!-- Solution Panel -->
        <div class="grid-panel" style="border-color:rgba(16,185,129,.3);border-top:5px solid var(--success);">
          <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px;">
            <div style="width:40px;height:40px;background:rgba(16,185,129,.15);border-radius:10px;display:flex;align-items:center;justify-content:center;">
              <span style="font-size:22px;font-weight:900;color:var(--success);">&#10003;</span>
            </div>
            <h3 style="font-size:28px;font-weight:700;color:var(--success);margin:0;">Solution</h3>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:14px;">
            <div style="background:rgba(16,185,129,.06);border-left:3px solid var(--success);padding:14px;border-radius:6px;">
              <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Solution point one</div>
            </div>
            <div style="background:rgba(16,185,129,.06);border-left:3px solid var(--success);padding:14px;border-radius:6px;">
              <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Solution point two</div>
            </div>
            <div style="background:rgba(16,185,129,.06);border-left:3px solid var(--success);padding:14px;border-radius:6px;">
              <div style="font-size:20px;color:var(--text-primary);line-height:1.5;">Solution point three</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required.

---

## 14. Agenda / Table of Contents

Numbered list of topics to be covered, often with speaker assignments. Used at the beginning of a presentation.

```html
<!-- SLIDE: Agenda -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Agenda</h1>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px 40px;width:100%;max-width:1500px;margin:0 auto;align-content:center;flex:1;">
        <!-- Agenda Item -->
        <div style="display:flex;align-items:center;gap:20px;background:var(--surface-card);border:1px solid var(--border-card);border-radius:14px;padding:20px 24px;">
          <div style="width:48px;height:48px;background:linear-gradient(135deg,var(--accent),var(--accent-light));border-radius:12px;display:flex;align-items:center;justify-content:center;flex-shrink:0;">
            <span style="font-size:24px;font-weight:900;color:white;">1</span>
          </div>
          <div style="flex:1;">
            <div style="font-size:22px;font-weight:700;color:var(--text-emphasis);">Section Title</div>
            <div style="font-size:16px;color:var(--text-muted);margin-top:4px;">Speaker Name</div>
          </div>
        </div>
        <!-- Repeat for items 2-6. Use single column for 3 or fewer items:
             grid-template-columns:1fr; max-width:750px; -->
      </div>
    </div>
  </div>
</div>
```

No JS required. For 3 items use single column, for 4-8 items use 2 columns.

---

## 15. Icon Grid

A grid of items each with an icon, title, and short description. Good for feature lists, service offerings, or capability overviews.

```html
<!-- SLIDE: Icon Grid -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Key Capabilities</h1>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:100%;flex:1;align-content:center;">
        <!-- Icon Card -->
        <div class="grid-panel" style="text-align:center;padding:28px 20px;">
          <div style="width:56px;height:56px;background:var(--bg-accent-tinted-strong);border:2px solid rgba(var(--accent-rgb),.3);border-radius:14px;display:flex;align-items:center;justify-content:center;margin:0 auto 16px;">
            <span style="font-size:28px;font-weight:900;color:var(--accent);">A</span>
          </div>
          <div style="font-size:22px;font-weight:700;color:var(--accent);margin-bottom:8px;">Feature Title</div>
          <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Brief description of this capability.</div>
        </div>
        <!-- Repeat for 6 or 9 cards. For 2x2 use repeat(2,1fr). For 4x2 use repeat(4,1fr). -->
      </div>
    </div>
  </div>
</div>
```

No JS required. Grid adapts: `repeat(2,1fr)` for 4 items, `repeat(3,1fr)` for 6-9, `repeat(4,1fr)` for 8.

---

## 16. Closing / CTA

The final slide with a call-to-action, contact info, or thank-you message. Keep the pattern name as `closing`, but for academic decks the default variant should usually be recap-driven rather than CTA-driven.

```html
<!-- SLIDE: Closing CTA -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="content-wrapper center-abs" style="max-width:1200px;">
      <div style="font-size:72px;font-weight:900;background:linear-gradient(135deg,var(--accent),var(--accent-light));-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:24px;">
        Thank You
      </div>
      <div style="font-size:28px;color:var(--text-emphasis);margin-bottom:48px;">Questions & Discussion</div>
      <div style="display:flex;gap:24px;justify-content:center;flex-wrap:wrap;">
        <div style="background:var(--surface-card);border:2px solid var(--border-card);border-radius:16px;padding:20px 32px;text-align:center;">
          <div style="font-size:16px;color:var(--text-muted);margin-bottom:6px;">Email</div>
          <div style="font-size:22px;font-weight:600;color:var(--accent);">contact@example.com</div>
        </div>
        <div style="background:var(--surface-card);border:2px solid var(--border-card);border-radius:16px;padding:20px 32px;text-align:center;">
          <div style="font-size:16px;color:var(--text-muted);margin-bottom:6px;">Website</div>
          <div style="font-size:22px;font-weight:600;color:var(--accent);">www.example.com</div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required.

### Academic Variant: `closing-summary-wide`

For course or research decks, the academic default should be: summary + recurring pattern + final takeaway. This is usually a better fit than a narrow contact/CTA ending.

```html
<!-- SLIDE: Closing (Academic Variant: closing-summary-wide) -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide" style="justify-content:center;">
      <h1 class="slide-title">What the Evidence Consistently Suggests</h1>
      <div class="grid-panel" style="width:100%;max-width:1560px;padding:32px 36px;gap:24px;">
        <div style="font-size:34px;font-weight:900;color:var(--accent);">Recurring pattern</div>
        <div style="font-size:28px;line-height:1.55;color:var(--text-primary);">
          Across mechanism, data, and scenario analysis, the same bottleneck keeps reappearing. Summarize that pattern here before the audience leaves the deck.
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;">
          <div style="background:var(--bg-accent-tinted);border-radius:16px;padding:20px;">
            <div style="font-size:18px;color:var(--text-muted);margin-bottom:6px;">Finding 1</div>
            <div style="font-size:24px;font-weight:800;color:var(--text-emphasis);">Short recap</div>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:16px;padding:20px;">
            <div style="font-size:18px;color:var(--text-muted);margin-bottom:6px;">Finding 2</div>
            <div style="font-size:24px;font-weight:800;color:var(--text-emphasis);">Short recap</div>
          </div>
          <div style="background:var(--bg-accent-tinted);border-radius:16px;padding:20px;">
            <div style="font-size:18px;color:var(--text-muted);margin-bottom:6px;">Takeaway</div>
            <div style="font-size:24px;font-weight:800;color:var(--text-emphasis);">One final sentence</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

Budget guidance:

- Final statement: 20-40 words
- Recap cards: 3 max
- Avoid narrow sidebars unless the slide is intentionally asymmetrical
- If the closing needs repeated width/max-width fixes, widen the summary block instead of compressing the quote

---

## 17. Comparison Table

A structured table comparing multiple items across criteria. Used for feature comparison, scenario analysis, or option evaluation.

```html
<!-- SLIDE: Comparison Table -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Strategy Comparison</h1>
      <div style="flex:1;display:flex;flex-direction:column;justify-content:center;">
        <div style="background:var(--surface-card);border:2px solid var(--border-card);border-radius:16px;overflow:hidden;">
          <table style="width:100%;border-collapse:collapse;font-size:20px;">
            <thead>
              <tr style="background:var(--bg-accent-tinted);">
                <th style="text-align:left;padding:16px 20px;color:var(--accent);font-weight:700;border-bottom:2px solid var(--border-card);">Criteria</th>
                <th style="text-align:center;padding:16px 20px;color:var(--accent);font-weight:700;border-bottom:2px solid var(--border-card);">Option A</th>
                <th style="text-align:center;padding:16px 20px;color:var(--accent);font-weight:700;border-bottom:2px solid var(--border-card);">Option B</th>
                <th style="text-align:center;padding:16px 20px;color:var(--accent);font-weight:700;border-bottom:2px solid var(--border-card);">Option C</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td style="padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--text-primary);">Risk Level</td>
                <td style="text-align:center;padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--success);font-weight:600;">Low</td>
                <td style="text-align:center;padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--warning);font-weight:600;">Medium</td>
                <td style="text-align:center;padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--danger);font-weight:600;">High</td>
              </tr>
              <tr>
                <td style="padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--text-primary);">Expected Return</td>
                <td style="text-align:center;padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--text-primary);">8-12%</td>
                <td style="text-align:center;padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--text-primary);">15-20%</td>
                <td style="text-align:center;padding:14px 20px;border-bottom:1px solid var(--border-chart);color:var(--text-primary);">25-35%</td>
              </tr>
              <!-- Add more rows -->
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required.

---

## 18. Matrix / 2x2 Grid

Four-quadrant matrix with labeled axes. Used for BCG matrix, priority matrices, skill-will analysis, or any 2-dimensional classification.

```html
<!-- SLIDE: 2x2 Matrix -->
<div class="slide content-slide" id="slideN">
  <div class="safe-viewport">
    <div class="unified-slide">
      <h1 class="slide-title">Priority Matrix</h1>
      <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;position:relative;">
        <!-- Y-axis label -->
        <div style="position:absolute;left:10px;top:50%;transform:translateX(-50%) rotate(-90deg);font-size:20px;font-weight:700;color:var(--text-muted);white-space:nowrap;">Impact</div>
        <!-- X-axis label -->
        <div style="font-size:20px;font-weight:700;color:var(--text-muted);margin-bottom:12px;">Effort</div>
        <!-- Matrix Grid -->
        <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px;width:85%;max-width:1400px;height:70%;">
          <!-- Top-Left: High Impact, Low Effort -->
          <div class="grid-panel" style="border-top:4px solid var(--success);text-align:center;justify-content:center;">
            <div style="font-size:26px;font-weight:800;color:var(--success);margin-bottom:8px;">Quick Wins</div>
            <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">High impact, low effort items</div>
          </div>
          <!-- Top-Right: High Impact, High Effort -->
          <div class="grid-panel" style="border-top:4px solid var(--accent);text-align:center;justify-content:center;">
            <div style="font-size:26px;font-weight:800;color:var(--accent);margin-bottom:8px;">Major Projects</div>
            <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">High impact, high effort items</div>
          </div>
          <!-- Bottom-Left: Low Impact, Low Effort -->
          <div class="grid-panel" style="border-top:4px solid var(--text-muted);text-align:center;justify-content:center;">
            <div style="font-size:26px;font-weight:800;color:var(--text-muted);margin-bottom:8px;">Fill-Ins</div>
            <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Low impact, low effort items</div>
          </div>
          <!-- Bottom-Right: Low Impact, High Effort -->
          <div class="grid-panel" style="border-top:4px solid var(--danger);text-align:center;justify-content:center;">
            <div style="font-size:26px;font-weight:800;color:var(--danger);margin-bottom:8px;">Avoid</div>
            <div style="font-size:18px;color:var(--text-primary);line-height:1.5;">Low impact, high effort items</div>
          </div>
        </div>
        <!-- Axis arrows -->
        <div style="display:flex;justify-content:space-between;width:85%;max-width:1400px;margin-top:4px;">
          <div style="font-size:16px;color:var(--text-muted);">Low</div>
          <div style="font-size:16px;color:var(--text-muted);">High</div>
        </div>
      </div>
    </div>
  </div>
</div>
```

No JS required.

---

## Adding a slide — complete checklist

When you add a new slide to the presentation, follow this exact checklist:

1. **Copy the full `<div class="slide">...</div>` block** from the pattern above
2. **Set a unique `id`** on the slide (e.g., `id="slide4"`)
3. **Add the id to `slideIds` array** in the JS: `const slideIds = ['slide1', 'slide2', 'slide3', 'slide4'];`
4. **`totalSlides` auto-updates** since it's `= slideIds.length`
5. **If the slide has charts**: add init function(s) + wire into `showSlide()`
6. **If the slide has no charts**: nothing else needed
7. **Remove `active` class** from all slides except slide1 (the first slide must have `class="slide cover-slide active"`)
