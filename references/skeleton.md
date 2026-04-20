# Complete Working Demo

This is a **complete, runnable HTML file**. Open it directly in a browser — it works. Use it as your starting point for every new presentation.

For v2 usage:

- Prefer `display: none / block` style slide gating over opacity-only cross-fades. It is less elegant, but much more robust against slide ghosting in real browser playback.
- Keep the existing pattern names, but feel free to use academic variants such as `cover-no-date`, `analysis-4-card-academic`, and `closing-summary-wide` when the deck is lecture-, coursework-, or research-oriented.
- If one slide needs 3 structural fixes in the debugger, stop patching and go back to pattern choice.

When adding slides: copy the full `<div class="slide">...</div>` block from `references/components.md`, add chart init functions if needed, and update the `slideIds` / `totalSlides` variables in the JS section.

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Presentation Title</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.2/dist/chart.umd.min.js"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap');

    /* ===== PALETTE: Replace :root with your chosen palette from references/palettes.md ===== */
    :root {
      --accent: #D97706; --accent-light: #F59E0B; --accent-lighter: #FBBF24;
      --accent-dark: #B45309; --accent-rgb: 217, 119, 6;
      --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
      --surface-card: rgba(30, 41, 59, 0.9); --surface-chart: rgba(15, 23, 42, 0.5);
      --border-card: rgba(217, 119, 6, 0.3); --border-chart: rgba(217, 119, 6, 0.2);
      --border-card-hover: rgba(217, 119, 6, 0.5);
      --bg-accent-tinted: rgba(217, 119, 6, 0.1); --bg-accent-tinted-strong: rgba(217, 119, 6, 0.15);
      --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #D97706; --text-muted: #64748B;
      --bg-dark: #1C1917; --bg-card: rgba(30, 41, 59, 0.9);
    }

    /* ===== RESET ===== */
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html, body { width: 100%; height: 100%; }
    body { font-family: 'Inter', sans-serif; background: var(--bg-dark); color: var(--text-primary); overflow: hidden; }

    /* ===== STAGE & SCALING ===== */
    .scale-wrapper { position: fixed; inset: 0; background: var(--bg-dark); overflow: hidden; }
    .presentation-stage { width: 1920px; height: 1080px; position: absolute; left: 50%; top: 50%; transform-origin: center; will-change: transform; }

    .safe-viewport {
      position: absolute; left: 0; right: 0; top: 5%; height: 90%;
      display: flex; flex-direction: column; justify-content: center; align-items: center;
      overflow: hidden; padding: 40px 48px;
    }

    /* ===== SLIDES ===== */
    .slide { position: absolute; inset: 0; display: none; }
    .slide.active { display: block; }

    .content-wrapper { width: 100%; max-width: 1824px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; text-align: center; flex: 1; }
    .center-abs { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 100%; max-width: 1824px; display: flex; flex-direction: column; align-items: center; text-align: center; }
    .unified-slide { width: 90%; height: 87%; margin: 0 auto; display: flex; flex-direction: column; }
    .unified-slide .slide-title { text-align: center; font-size: 54px; font-weight: 900; color: var(--accent); margin-bottom: 40px; }

    /* ===== COVER SLIDE ===== */
    .title { font-size: 112px; font-weight: 900; margin-bottom: 16px; background: linear-gradient(135deg, var(--accent), var(--accent-light)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .subtitle { font-size: 48px; color: var(--text-emphasis); margin-bottom: 32px; }
    .team-section { background: var(--surface-card); border: 2px solid var(--border-card); border-radius: 24px; padding: 24px; margin: 16px auto; max-width: 1632px; }
    .team-title { font-size: 35px; font-weight: 700; color: var(--accent); margin-bottom: 24px; letter-spacing: .05em; text-transform: uppercase; }
    .team-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; max-width: 1200px; margin: 0 auto; }
    .team-member { background: var(--bg-accent-tinted); border: 1px solid var(--border-card); border-radius: 16px; padding: 24px 16px; }
    .member-name { font-weight: 700; color: var(--text-primary); margin-bottom: 8px; font-size: 28px; }
    .member-role { font-size: 24px; color: var(--accent); font-weight: 600; }
    .date { font-size: 28px; color: var(--text-muted); margin-top: 8px; }

    /* ===== PART DIVIDER ===== */
    .part-announcement { background: rgba(var(--accent-rgb), 0.9); border: 2px solid var(--border-card); border-radius: 24px; padding: 48px 64px; max-width: 1536px; }
    .part-number { font-size: 56px; font-weight: 900; color: var(--text-primary); margin-bottom: 24px; letter-spacing: .1em; text-transform: uppercase; }
    .part-title { font-size: 56px; font-weight: 700; color: var(--text-primary); margin-bottom: 16px; line-height: 1.2; }
    .speaker-info { font-size: 28px; color: var(--text-primary); margin-top: 24px; }

    /* ===== CORNER LOGO ===== */
    .corner-logo { position: absolute; top: 40px; right: 48px; width: 100px; height: 100px; z-index: 100; }
    .corner-logo img { width: 100%; height: 100%; object-fit: contain; }

    /* ===== NAVIGATION ===== */
    .navigation { position: absolute; bottom: 24px; left: 50%; transform: translateX(-50%); display: flex; gap: 16px; z-index: 1000; }
    .nav-btn { background: var(--accent); border: none; color: #fff; padding: 12px 24px; border-radius: 12px; cursor: pointer; font-weight: 700; font-size: 18px; }
    .nav-btn:disabled { opacity: .4; cursor: not-allowed; }
    .slide-indicator { position: absolute; bottom: 18px; left: 50%; transform: translateX(-50%); display: flex; gap: 12px; z-index: 1000; }
    .indicator { width: 12px; height: 12px; border-radius: 50%; background: rgba(255,255,255,.3); transition: .4s; cursor: pointer; }
    .indicator.active { background: var(--accent); width: 40px; border-radius: 6px; }

    /* ===== CARD COMPONENTS ===== */
    .grid-panel { background: var(--surface-card); border: 2px solid var(--border-card); border-radius: 18px; padding: 20px; display: flex; flex-direction: column; transition: all 0.25s ease; }
    .grid-panel:hover { box-shadow: 0 8px 25px rgba(var(--accent-rgb), 0.15); border-color: var(--border-card-hover); }
    .chart-area { background: var(--surface-card); border: 2px solid var(--border-card); border-radius: 24px; padding: 16px; display: flex; flex-direction: column; }
    .chart-title { font-size: 26px; font-weight: 700; color: var(--accent); margin-bottom: 12px; text-align: center; }
    .chart-container { flex: 1; background: var(--surface-chart); border: 1px solid var(--border-chart); border-radius: 16px; padding: 10px; position: relative; min-height: 260px; }
    .key-metric-card { background: var(--bg-accent-tinted-strong); border: 2px solid rgba(var(--accent-rgb), 0.4); border-radius: 16px; padding: 14px; display: flex; flex-direction: column; justify-content: center; align-items: center; }
    .key-metric-value { font-size: 34px; font-weight: 900; color: var(--accent); margin-bottom: 6px; }
    .key-metric-label { color: var(--text-primary); font-size: 20px; margin-bottom: 4px; font-weight: 600; }

    /* ===== LIGHT THEME OVERRIDES ===== */
    /* Uncomment ALL of the following if using a light palette */
    /*
    body { background: var(--bg-dark); }
    .scale-wrapper { background: var(--bg-dark); }
    .chart-area, .grid-panel, .team-section, .key-metric-card,
    .risk-metric-card, .part-announcement, .insight-section {
      background: var(--surface-card); box-shadow: 0 2px 12px rgba(0,0,0,.06);
    }
    .chart-container, .canvas-wrap { border-color: rgba(0,0,0,.08); }
    .indicator { background: rgba(0,0,0,.15); }
    .indicator.active { background: var(--accent); }
    */
  </style>
</head>
<body>
  <div class="scale-wrapper">
    <div class="presentation-stage" id="stage">

      <div class="corner-logo">
        <img src="" alt="Logo" onerror="this.style.display='none'">
      </div>

      <!-- ========== SLIDE 1: COVER ========== -->
      <div class="slide cover-slide active" id="slide1">
        <div class="safe-viewport">
          <div class="content-wrapper">
            <h1 class="title">Presentation Title</h1>
            <h2 class="subtitle">Subtitle Goes Here</h2>
            <div class="team-section">
              <h3 class="team-title">TEAM MEMBERS</h3>
              <div class="team-grid">
                <div class="team-member">
                  <div class="member-name">Alice Chen</div>
                  <div class="member-role">Speaker 1</div>
                </div>
                <div class="team-member">
                  <div class="member-name">Bob Wang</div>
                  <div class="member-role">Speaker 2</div>
                </div>
                <div class="team-member">
                  <div class="member-name">Carol Li</div>
                  <div class="member-role">Speaker 3</div>
                </div>
                <div class="team-member">
                  <div class="member-name">David Zhang</div>
                  <div class="member-role">Speaker 4</div>
                </div>
              </div>
            </div>
            <div class="date">October 2025</div>
            <!-- Academic cover variant: remove the team/date block entirely if the slide should read like a paper title page instead of a team pitch. -->
          </div>
        </div>
      </div>

      <!-- ========== SLIDE 2: PART DIVIDER ========== -->
      <div class="slide content-slide" id="slide2">
        <div class="safe-viewport">
          <div class="content-wrapper center-abs">
            <div class="part-announcement">
              <div class="part-number">Part 1</div>
              <div class="part-title">Section Title</div>
              <div class="speaker-info">Speaker: Alice Chen</div>
            </div>
          </div>
        </div>
      </div>

      <!-- ========== SLIDE 3: CHART + METRICS ========== -->
      <div class="slide content-slide" id="slide3">
        <div class="safe-viewport">
          <div class="unified-slide">
            <h1 class="slide-title">Performance Analysis</h1>
            <div style="display:grid;grid-template-columns:7fr 3fr;gap:24px;width:100%;flex:1;min-height:0;">
              <div class="chart-area">
                <div class="chart-title">Portfolio vs Benchmark</div>
                <div class="chart-container">
                  <canvas id="mainChart"></canvas>
                </div>
              </div>
              <div style="display:grid;grid-template-rows:repeat(3,1fr);gap:16px;">
                <div class="key-metric-card">
                  <div class="key-metric-value">+238%</div>
                  <div class="key-metric-label">Annual Return</div>
                </div>
                <div class="key-metric-card">
                  <div class="key-metric-value">4.69</div>
                  <div class="key-metric-label">Sharpe Ratio</div>
                </div>
                <div class="key-metric-card">
                  <div class="key-metric-value">+91%</div>
                  <div class="key-metric-label">Alpha</div>
                </div>
              </div>
            </div>
            <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;width:100%;margin-top:20px;">
              <div class="grid-panel" style="padding:18px;text-align:center;">
                <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">3.07</div>
                <div style="color:var(--text-muted);font-size:20px;">Beta</div>
              </div>
              <div class="grid-panel" style="padding:18px;text-align:center;">
                <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">18.2%</div>
                <div style="color:var(--text-muted);font-size:20px;">Volatility</div>
              </div>
              <div class="grid-panel" style="padding:18px;text-align:center;">
                <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">-12.3%</div>
                <div style="color:var(--text-muted);font-size:20px;">Max Drawdown</div>
              </div>
              <div class="grid-panel" style="padding:18px;text-align:center;">
                <div style="font-size:34px;font-weight:900;color:var(--text-emphasis);">1.52</div>
                <div style="color:var(--text-muted);font-size:20px;">Info Ratio</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- ========== ADD MORE SLIDES HERE ========== -->

    </div>

    <!-- Navigation -->
    <div class="navigation">
      <button class="nav-btn" id="prevBtn" onclick="changeSlide(-1)">&#9664; Prev</button>
      <button class="nav-btn" id="nextBtn" onclick="changeSlide(1)">Next &#9654;</button>
    </div>
    <div class="slide-indicator" id="indicators"></div>
  </div>

  <script>
    /* ===== AUTO-SCALING ===== */
    const SAFE_MARGIN = 16, W = 1920, H = 1080;
    function applyStageScale() {
      const s = document.getElementById('stage'); if (!s) return;
      const sw = Math.max(0, innerWidth - SAFE_MARGIN * 2);
      const sh = Math.max(0, innerHeight - SAFE_MARGIN * 2);
      const k = Math.min(sw / W, sh / H);
      s.style.transform = `translate(-50%,-50%) scale(${k})`;
    }
    requestAnimationFrame(applyStageScale);
    addEventListener('resize', () => requestAnimationFrame(applyStageScale));

    /* ===== SLIDE NAVIGATION =====
     * IMPORTANT: When adding/removing slides, you MUST:
     * 1. Add the slide's id to slideIds array below
     * 2. Update totalSlides to match the array length
     * 3. The slide number (1-based) = its index in slideIds + 1
     */
    let currentSlide = 1;
    const slideIds = ['slide1', 'slide2', 'slide3'];
    const totalSlides = slideIds.length;

    // Generate indicator dots
    const indContainer = document.getElementById('indicators');
    for (let i = 0; i < totalSlides; i++) {
      const dot = document.createElement('div');
      dot.className = 'indicator' + (i === 0 ? ' active' : '');
      dot.onclick = () => goToSlide(i + 1);
      indContainer.appendChild(dot);
    }

    function showSlide(n) {
      if (n > totalSlides) currentSlide = 1;
      else if (n < 1) currentSlide = totalSlides;
      else currentSlide = n;

      document.querySelectorAll('.slide').forEach(s => s.classList.remove('active'));
      document.querySelectorAll('.indicator').forEach(i => i.classList.remove('active'));
      document.getElementById(slideIds[currentSlide - 1]).classList.add('active');
      document.querySelectorAll('.indicator')[currentSlide - 1].classList.add('active');
      document.getElementById('prevBtn').disabled = currentSlide === 1;
      document.getElementById('nextBtn').disabled = currentSlide === totalSlides;

      /* ===== LAZY CHART INIT =====
       * Create charts ONLY when their slide first becomes active.
       * Pattern: check currentSlide number + window.__xxxInited flag.
       */
      if (currentSlide === 3 && !window.__mainChartInited) {
        setTimeout(initMainChart, 100);
        window.__mainChartInited = true;
      }
      // ADD MORE CHART INITS HERE:
      // if (currentSlide === 4 && !window.__chart4Inited) { setTimeout(initChart4, 100); window.__chart4Inited = true; }
    }

    function changeSlide(n) { showSlide(currentSlide + n); }
    function goToSlide(n) { showSlide(n); }

    addEventListener('keydown', e => {
      if (['ArrowLeft', 'ArrowUp'].includes(e.key)) changeSlide(-1);
      if (['ArrowRight', 'ArrowDown'].includes(e.key)) changeSlide(1);
    });
    addEventListener('contextmenu', e => e.preventDefault());
    addEventListener('dblclick', () => {
      if (!document.fullscreenElement) document.documentElement.requestFullscreen();
      else document.exitFullscreen();
    });

    showSlide(currentSlide);

    /* ===== CHART INIT FUNCTIONS =====
     * Each chart gets its own init function.
     * Always set: responsive:true, maintainAspectRatio:false
     * Use theme colors from CSS variables via getComputedStyle.
     */
    function initMainChart() {
      const ctx = document.getElementById('mainChart');
      if (!ctx) return;
      const cs = getComputedStyle(document.documentElement);
      const accent = cs.getPropertyValue('--accent').trim();
      const accentLight = cs.getPropertyValue('--accent-light').trim();
      const muted = cs.getPropertyValue('--text-muted').trim();

      new Chart(ctx, {
        type: 'line',
        data: {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
          datasets: [
            {
              label: 'Portfolio',
              data: [100, 112, 115, 118, 122, 128],
              borderColor: accent,
              backgroundColor: accent + '20',
              fill: true, tension: 0.4, borderWidth: 3, pointRadius: 4,
            },
            {
              label: 'Benchmark',
              data: [100, 101, 102, 103, 104, 105],
              borderColor: muted,
              backgroundColor: 'transparent',
              borderWidth: 2, borderDash: [5,5], tension: 0.4, pointRadius: 0,
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { labels: { color: cs.getPropertyValue('--text-primary').trim(), font: { size: 14, weight: '600' } } }
          },
          scales: {
            x: { ticks: { color: muted }, grid: { color: 'rgba(255,255,255,.06)' } },
            y: { ticks: { color: muted }, grid: { color: 'rgba(255,255,255,.06)' } }
          }
        }
      });
    }
  </script>
</body>
</html>
```

## How to use this demo

1. Copy the entire template into a new `.html` file — it opens and works immediately
2. Replace the `:root` block with your chosen palette from `references/palettes.md`
3. For light palettes, uncomment the Light Theme Overrides section
4. Replace content (titles, text, data) with your actual content
5. Add more slides by copying patterns from `references/components.md`
6. **After adding/removing slides, update `slideIds` array** — add the new slide's `id` in order
7. Add chart init functions at the bottom following the `initMainChart` pattern
8. Wire chart inits into the `showSlide()` function using the `currentSlide` + `__xxxInited` pattern

## Checklist before delivery

- [ ] `slideIds` array matches all slide `id` attributes in order
- [ ] `totalSlides` = `slideIds.length` (computed automatically in the demo)
- [ ] Every chart canvas has an `id` and a matching init function
- [ ] Every chart init is wired into `showSlide()` with a `__xxxInited` flag
- [ ] No text below 14px
- [ ] No content extends outside the safe viewport
- [ ] Light palette overrides are uncommented if using a light palette
