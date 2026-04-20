# Color Palettes

Curated from [ColorHunt](https://colorhunt.co/palettes/popular). Each palette has 4 colors mapped to semantic roles in the presentation.

## How to read a palette

```
[bg] [surface] [accent] [accent-light]
```

- **bg** — page background (darkest for dark palettes, lightest for light palettes)
- **surface** — card/panel background
- **accent** — primary accent color (titles, highlights, borders)
- **accent-light** — secondary accent (gradients, hover states, charts)

From these 4 base colors, the full CSS variable set is derived following the rules in `skeleton.md`.

## Dark palettes

### 1. Amber Gold
```
#1C1917  #292524  #D97706  #FBBF24
```
Warm, prestigious, finance-worthy. The gold standard for business presentations.

```css
:root {
  --accent: #D97706; --accent-light: #F59E0B; --accent-lighter: #FBBF24;
  --accent-dark: #B45309; --accent-rgb: 217, 119, 6;
  --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
  --surface-card: rgba(41, 37, 36, 0.9); --surface-chart: rgba(28, 25, 23, 0.5);
  --border-card: rgba(217, 119, 6, 0.3); --border-chart: rgba(217, 119, 6, 0.2);
  --border-card-hover: rgba(217, 119, 6, 0.5);
  --bg-accent-tinted: rgba(217, 119, 6, 0.1); --bg-accent-tinted-strong: rgba(217, 119, 6, 0.15);
  --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #D97706; --text-muted: #78716C;
  --bg-dark: #1C1917; --bg-card: rgba(41, 37, 36, 0.9);
}
```
Chart colors: `#D97706 #F59E0B #10B981 #06B6D4 #EF4444 #8B5CF6`

### 2. Deep Teal
```
#0A1A1A  #1A2E2E  #0D9488  #5EEAD4
```
Cool precision, analytical clarity. Data-heavy presentations.

```css
:root {
  --accent: #0D9488; --accent-light: #14B8A6; --accent-lighter: #5EEAD4;
  --accent-dark: #0F766E; --accent-rgb: 13, 148, 136;
  --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
  --surface-card: rgba(26, 46, 46, 0.9); --surface-chart: rgba(10, 26, 26, 0.5);
  --border-card: rgba(13, 148, 136, 0.3); --border-chart: rgba(13, 148, 136, 0.2);
  --border-card-hover: rgba(13, 148, 136, 0.5);
  --bg-accent-tinted: rgba(13, 148, 136, 0.1); --bg-accent-tinted-strong: rgba(13, 148, 136, 0.15);
  --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #14B8A6; --text-muted: #64748B;
  --bg-dark: #0A1A1A; --bg-card: rgba(26, 46, 46, 0.9);
}
```
Chart colors: `#0D9488 #14B8A6 #F59E0B #06B6D4 #EF4444 #8B5CF6`

### 3. Crimson Night
```
#1A0A10  #2D1525  #E11D48  #FDA4AF
```
Bold energy, modern confidence. Attention-grabbing pitches.

```css
:root {
  --accent: #E11D48; --accent-light: #F43F5E; --accent-lighter: #FDA4AF;
  --accent-dark: #BE123C; --accent-rgb: 225, 29, 72;
  --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
  --surface-card: rgba(45, 21, 37, 0.9); --surface-chart: rgba(26, 10, 16, 0.5);
  --border-card: rgba(225, 29, 72, 0.3); --border-chart: rgba(225, 29, 72, 0.2);
  --border-card-hover: rgba(225, 29, 72, 0.5);
  --bg-accent-tinted: rgba(225, 29, 72, 0.1); --bg-accent-tinted-strong: rgba(225, 29, 72, 0.15);
  --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #F43F5E; --text-muted: #78716C;
  --bg-dark: #1A0A10; --bg-card: rgba(45, 21, 37, 0.9);
}
```
Chart colors: `#E11D48 #F43F5E #10B981 #06B6D4 #F59E0B #8B5CF6`

### 4. Forest Shadow
```
#0A1A0E  #152A1A  #059669  #6EE7B7
```
Growth, nature-inspired stability. ESG, sustainability, biotech.

```css
:root {
  --accent: #059669; --accent-light: #10B981; --accent-lighter: #6EE7B7;
  --accent-dark: #047857; --accent-rgb: 5, 150, 105;
  --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
  --surface-card: rgba(21, 42, 26, 0.9); --surface-chart: rgba(10, 26, 14, 0.5);
  --border-card: rgba(5, 150, 105, 0.3); --border-chart: rgba(5, 150, 105, 0.2);
  --border-card-hover: rgba(5, 150, 105, 0.5);
  --bg-accent-tinted: rgba(5, 150, 105, 0.1); --bg-accent-tinted-strong: rgba(5, 150, 105, 0.15);
  --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #10B981; --text-muted: #78716C;
  --bg-dark: #0A1A0E; --bg-card: rgba(21, 42, 26, 0.9);
}
```
Chart colors: `#059669 #10B981 #F59E0B #06B6D4 #EF4444 #8B5CF6`

### 5. Silver Elite
```
#111214  #1F2228  #9CA3AF  #F3F4F6
```
Minimalist authority. Lets content speak. Corporate reports.

```css
:root {
  --accent: #9CA3AF; --accent-light: #D1D5DB; --accent-lighter: #F3F4F6;
  --accent-dark: #6B7280; --accent-rgb: 156, 163, 175;
  --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
  --surface-card: rgba(31, 34, 40, 0.9); --surface-chart: rgba(17, 18, 20, 0.5);
  --border-card: rgba(156, 163, 175, 0.3); --border-chart: rgba(156, 163, 175, 0.2);
  --border-card-hover: rgba(156, 163, 175, 0.5);
  --bg-accent-tinted: rgba(156, 163, 175, 0.1); --bg-accent-tinted-strong: rgba(156, 163, 175, 0.15);
  --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #D1D5DB; --text-muted: #6B7280;
  --bg-dark: #111214; --bg-card: rgba(31, 34, 40, 0.9);
}
```
Chart colors: `#9CA3AF #D1D5DB #F59E0B #06B6D4 #EF4444 #10B981`

### 6. Volcanic Orange
```
#1A0805  #2D1208  #E6501B  #FB923C
```
Intense, attention-grabbing. Product launches, bold claims. From [ColorHunt](https://colorhunt.co).

```css
:root {
  --accent: #E6501B; --accent-light: #F97316; --accent-lighter: #FB923C;
  --accent-dark: #C2410C; --accent-rgb: 230, 80, 27;
  --success: #10B981; --warning: #F59E0B; --danger: #EF4444; --info: #06B6D4;
  --surface-card: rgba(45, 18, 8, 0.9); --surface-chart: rgba(26, 8, 5, 0.5);
  --border-card: rgba(230, 80, 27, 0.3); --border-chart: rgba(230, 80, 27, 0.2);
  --border-card-hover: rgba(230, 80, 27, 0.5);
  --bg-accent-tinted: rgba(230, 80, 27, 0.1); --bg-accent-tinted-strong: rgba(230, 80, 27, 0.15);
  --text-primary: #E5E7EB; --text-emphasis: #FFFFFF; --text-accent: #F97316; --text-muted: #78716C;
  --bg-dark: #1A0805; --bg-card: rgba(45, 18, 8, 0.9);
}
```
Chart colors: `#E6501B #F97316 #10B981 #06B6D4 #EF4444 #8B5CF6`

---

## Light palettes

Light palettes invert the surface hierarchy. Apply the additional overrides at the end of each block.

### 7. Paper Navy
```
#F8FAFC  #FFFFFF  #1E40AF  #3B82F6
```
Classic academic, research. Thesis defense, scholarly talks.

```css
:root {
  --accent: #1E40AF; --accent-light: #2563EB; --accent-lighter: #3B82F6;
  --accent-dark: #1E3A8A; --accent-rgb: 30, 64, 175;
  --success: #15803D; --warning: #A16207; --danger: #B91C1C; --info: #0369A1;
  --surface-card: rgba(255, 255, 255, 0.95); --surface-chart: rgba(248, 250, 252, 1);
  --border-card: rgba(30, 64, 175, 0.2); --border-chart: rgba(30, 64, 175, 0.1);
  --border-card-hover: rgba(30, 64, 175, 0.35);
  --bg-accent-tinted: rgba(30, 64, 175, 0.05); --bg-accent-tinted-strong: rgba(30, 64, 175, 0.08);
  --text-primary: #1E293B; --text-emphasis: #0F172A; --text-accent: #1E40AF; --text-muted: #64748B;
  --bg-dark: #F8FAFC; --bg-card: rgba(255, 255, 255, 0.95);
}
/* Light overrides */
body { background: #F8FAFC; color: #1E293B; }
.scale-wrapper { background: #F8FAFC; }
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95); box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.chart-container, .canvas-wrap { background: rgba(248, 250, 252, 1); border-color: rgba(30, 64, 175, 0.1); }
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
```
Chart colors: `#1E40AF #3B82F6 #15803D #0369A1 #B91C1C #A16207`

### 8. Cloud Teal
```
#F1F5F9  #FFFFFF  #0F766E  #14B8A6
```
Modern corporate, boardroom polish.

```css
:root {
  --accent: #0F766E; --accent-light: #14B8A6; --accent-lighter: #5EEAD4;
  --accent-dark: #115E59; --accent-rgb: 15, 118, 110;
  --success: #15803D; --warning: #A16207; --danger: #B91C1C; --info: #0369A1;
  --surface-card: rgba(255, 255, 255, 0.95); --surface-chart: rgba(241, 245, 249, 1);
  --border-card: rgba(15, 118, 110, 0.2); --border-chart: rgba(15, 118, 110, 0.1);
  --border-card-hover: rgba(15, 118, 110, 0.35);
  --bg-accent-tinted: rgba(15, 118, 110, 0.05); --bg-accent-tinted-strong: rgba(15, 118, 110, 0.08);
  --text-primary: #1E293B; --text-emphasis: #0F172A; --text-accent: #0F766E; --text-muted: #64748B;
  --bg-dark: #F1F5F9; --bg-card: rgba(255, 255, 255, 0.95);
}
body { background: #F1F5F9; color: #1E293B; }
.scale-wrapper { background: #F1F5F9; }
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95); box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.chart-container, .canvas-wrap { background: rgba(241, 245, 249, 1); border-color: rgba(15, 118, 110, 0.1); }
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
```
Chart colors: `#0F766E #14B8A6 #A16207 #0369A1 #B91C1C #15803D`

### 9. Warm Terracotta
```
#FEFCF7  #FFFFFF  #C2410C  #EA580C
```
Warm professional, approachable. Team presentations, creative pitches.

```css
:root {
  --accent: #C2410C; --accent-light: #EA580C; --accent-lighter: #FB923C;
  --accent-dark: #9A3412; --accent-rgb: 194, 65, 12;
  --success: #15803D; --warning: #A16207; --danger: #B91C1C; --info: #0369A1;
  --surface-card: rgba(255, 255, 255, 0.95); --surface-chart: rgba(254, 252, 247, 1);
  --border-card: rgba(194, 65, 12, 0.2); --border-chart: rgba(194, 65, 12, 0.1);
  --border-card-hover: rgba(194, 65, 12, 0.35);
  --bg-accent-tinted: rgba(194, 65, 12, 0.05); --bg-accent-tinted-strong: rgba(194, 65, 12, 0.08);
  --text-primary: #292524; --text-emphasis: #1C1917; --text-accent: #C2410C; --text-muted: #78716C;
  --bg-dark: #FEFCF7; --bg-card: rgba(255, 255, 255, 0.95);
}
body { background: #FEFCF7; color: #292524; }
.scale-wrapper { background: #FEFCF7; }
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95); box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.chart-container, .canvas-wrap { background: rgba(254, 252, 247, 1); border-color: rgba(194, 65, 12, 0.1); }
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
```
Chart colors: `#C2410C #EA580C #15803D #0369A1 #B91C1C #A16207`

### 10. Lavender Mist
```
#F2EAE0  #FFFFFF  #9B8EC7  #BDA6CE
```
Soft creative, dreamy. Design portfolios, art talks. [ColorHunt #1 most popular palette](https://colorhunt.co).

```css
:root {
  --accent: #9B8EC7; --accent-light: #BDA6CE; --accent-lighter: #D4C5E5;
  --accent-dark: #7B6DA8; --accent-rgb: 155, 142, 199;
  --success: #15803D; --warning: #A16207; --danger: #B91C1C; --info: #0369A1;
  --surface-card: rgba(255, 255, 255, 0.95); --surface-chart: rgba(242, 234, 224, 1);
  --border-card: rgba(155, 142, 199, 0.2); --border-chart: rgba(155, 142, 199, 0.1);
  --border-card-hover: rgba(155, 142, 199, 0.35);
  --bg-accent-tinted: rgba(155, 142, 199, 0.05); --bg-accent-tinted-strong: rgba(155, 142, 199, 0.08);
  --text-primary: #292524; --text-emphasis: #1C1917; --text-accent: #9B8EC7; --text-muted: #78716C;
  --bg-dark: #F2EAE0; --bg-card: rgba(255, 255, 255, 0.95);
}
body { background: #F2EAE0; color: #292524; }
.scale-wrapper { background: #F2EAE0; }
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95); box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.chart-container, .canvas-wrap { background: rgba(242, 234, 224, 1); border-color: rgba(155, 142, 199, 0.1); }
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
```
Chart colors: `#9B8EC7 #BDA6CE #A16207 #0369A1 #B91C1C #15803D`

### 11. Sage Garden
```
#F5F8F0  #FFFFFF  #546B41  #99AD7A
```
Natural, calm, earthy. Environmental, wellness, organic brands. From [ColorHunt](https://colorhunt.co).

```css
:root {
  --accent: #546B41; --accent-light: #6B854F; --accent-lighter: #99AD7A;
  --accent-dark: #3D4F30; --accent-rgb: 84, 107, 65;
  --success: #15803D; --warning: #A16207; --danger: #B91C1C; --info: #0369A1;
  --surface-card: rgba(255, 255, 255, 0.95); --surface-chart: rgba(245, 248, 240, 1);
  --border-card: rgba(84, 107, 65, 0.2); --border-chart: rgba(84, 107, 65, 0.1);
  --border-card-hover: rgba(84, 107, 65, 0.35);
  --bg-accent-tinted: rgba(84, 107, 65, 0.05); --bg-accent-tinted-strong: rgba(84, 107, 65, 0.08);
  --text-primary: #292524; --text-emphasis: #1C1917; --text-accent: #546B41; --text-muted: #78716C;
  --bg-dark: #F5F8F0; --bg-card: rgba(255, 255, 255, 0.95);
}
body { background: #F5F8F0; color: #292524; }
.scale-wrapper { background: #F5F8F0; }
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95); box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.chart-container, .canvas-wrap { background: rgba(245, 248, 240, 1); border-color: rgba(84, 107, 65, 0.1); }
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
```
Chart colors: `#546B41 #99AD7A #A16207 #0369A1 #B91C1C #DCCCAC`

### 12. Blush Coral
```
#FFF5F0  #FFFFFF  #E8637A  #F9A8BB
```
Warm, approachable, soft. Lifestyle brands, fashion, food.

```css
:root {
  --accent: #E8637A; --accent-light: #F08898; --accent-lighter: #F9A8BB;
  --accent-dark: #C94D64; --accent-rgb: 232, 99, 122;
  --success: #15803D; --warning: #A16207; --danger: #B91C1C; --info: #0369A1;
  --surface-card: rgba(255, 255, 255, 0.95); --surface-chart: rgba(255, 245, 240, 1);
  --border-card: rgba(232, 99, 122, 0.2); --border-chart: rgba(232, 99, 122, 0.1);
  --border-card-hover: rgba(232, 99, 122, 0.35);
  --bg-accent-tinted: rgba(232, 99, 122, 0.05); --bg-accent-tinted-strong: rgba(232, 99, 122, 0.08);
  --text-primary: #292524; --text-emphasis: #1C1917; --text-accent: #E8637A; --text-muted: #78716C;
  --bg-dark: #FFF5F0; --bg-card: rgba(255, 255, 255, 0.95);
}
body { background: #FFF5F0; color: #292524; }
.scale-wrapper { background: #FFF5F0; }
.chart-area, .grid-panel, .team-section, .key-metric-card,
.risk-metric-card, .part-announcement, .insight-section {
  background: rgba(255, 255, 255, 0.95); box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.chart-container, .canvas-wrap { background: rgba(255, 245, 240, 1); border-color: rgba(232, 99, 122, 0.1); }
.indicator { background: rgba(0, 0, 0, 0.15); }
.indicator.active { background: var(--accent); }
```
Chart colors: `#E8637A #F9A8BB #15803D #0369A1 #A16207 #B91C1C`

---

## Custom palettes

When the user provides their own 4-color palette (e.g., from ColorHunt), map the colors to semantic roles:

- **Dark palettes**: colors ordered from darkest to lightest → bg, surface, accent, accent-light
- **Light palettes**: colors ordered from lightest to darkest → bg, surface, accent, accent-light

Then derive the full CSS variable set following the same pattern as the palettes above. Key rules:
- `--accent-rgb` = accent color split as `R, G, B` (for rgba usage)
- Surface opacity: 0.9 for cards, 0.5 for chart backgrounds
- Border opacity: 0.3 for cards, 0.2 for charts, 0.5 on hover
- Tinted backgrounds: 0.05 (subtle) and 0.08 (strong)
- Text: primary = light gray (dark themes) or dark slate (light themes), muted = desaturated
- Light themes require the additional CSS overrides shown above (inverted surface hierarchy)
