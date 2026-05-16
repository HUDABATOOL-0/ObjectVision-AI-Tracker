"""
styles.py — ObjectVision
All CSS here. Edit look & feel without touching any logic.
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --bg:       #07090f;
  --bg2:      #0d1117;
  --surface:  #0f1520;
  --surface2: #18202e;
  --border:   #1e2d42;
  --border2:  #2a3d57;
  --accent:   #7c3aed;
  --accent2:  #3b82f6;
  --accent3:  #06b6d4;
  --green:    #22c55e;
  --amber:    #f59e0b;
  --red:      #ef4444;
  --txt:      #e2e8f0;
  --txt2:     #64748b;
  --txt3:     #2a3d57;
  --font:     'Syne', sans-serif;
  --mono:     'DM Mono', monospace;
  --r:        12px;
  --r-lg:     20px;
}

body, .gradio-container {
  background: var(--bg) !important;
  font-family: var(--font) !important;
  color: var(--txt) !important;
  min-height: 100vh;
}
.gradio-container { max-width: 1200px !important; padding: 0 24px 48px !important; }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--bg2); }
::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 2px; }

/* ── Hero ──────────────────────────────── */
#hv-hero {
  padding: 44px 0 30px;
  text-align: center;
}
.hv-logo-ring {
  width: 54px; height: 54px; border-radius: 16px;
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  display: flex; align-items: center; justify-content: center;
  margin: 0 auto 14px; font-size: 26px;
  box-shadow: 0 0 32px rgba(124,58,237,.45);
  animation: glow 3s ease-in-out infinite;
}
@keyframes glow {
  0%,100% { box-shadow: 0 0 32px rgba(124,58,237,.4); }
  50%      { box-shadow: 0 0 48px rgba(59,130,246,.5); }
}
.hv-title {
  font-size: 3.2rem; font-weight: 800; letter-spacing: -2px; line-height: 1;
  background: linear-gradient(135deg, #c084fc 0%, #818cf8 45%, #38bdf8 100%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}
.hv-sub {
  font-family: var(--mono); font-size: 0.76rem;
  color: var(--txt2); letter-spacing: .08em; margin-top: 10px;
}
.hv-rule {
  width: 80px; height: 1px;
  background: linear-gradient(90deg, transparent, var(--accent), var(--accent2), transparent);
  margin: 18px auto 0;
}

/* ── Main card ─────────────────────────── */
.hv-panel.single {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--r-lg);
  padding: 28px 28px 24px;
  position: relative;
  overflow: hidden;
}
.hv-panel.single::before {
  content: '';
  position: absolute; top: 0; left: 0; right: 0; height: 2px;
  background: linear-gradient(90deg, var(--accent), var(--accent2), var(--accent3));
}

/* ── Section labels ────────────────────── */
.hv-section-label {
  font-size: 10px; font-weight: 700;
  text-transform: uppercase; letter-spacing: .14em;
  color: var(--txt2); margin-bottom: 8px;
}

/* ── Dropdown ──────────────────────────── */
.hv-dropdown select,
.hv-dropdown .wrap-inner {
  background: var(--surface2) !important;
  border: 1px solid var(--border2) !important;
  border-radius: var(--r) !important;
  color: var(--txt) !important;
  font-family: var(--font) !important;
  font-size: 15px !important;
  font-weight: 600 !important;
  padding: 12px 16px !important;
  cursor: pointer !important;
  transition: border-color .2s !important;
}
.hv-dropdown select:focus,
.hv-dropdown .wrap-inner:focus-within {
  border-color: var(--accent) !important;
  outline: none !important;
}

/* ── Buttons ───────────────────────────── */
button.hv-start {
  background: linear-gradient(135deg, var(--accent) 0%, #4338ca 100%) !important;
  border: none !important; border-radius: var(--r) !important;
  color: #fff !important; font-family: var(--font) !important;
  font-weight: 700 !important; font-size: 14px !important;
  letter-spacing: .04em !important; padding: 13px 0 !important;
  width: 100% !important; cursor: pointer !important;
  transition: all .2s !important;
  box-shadow: 0 4px 20px rgba(124,58,237,.35) !important;
}
button.hv-start:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 32px rgba(124,58,237,.55) !important;
}

button.hv-stop {
  background: rgba(239,68,68,.08) !important;
  border: 1px solid rgba(239,68,68,.28) !important;
  border-radius: var(--r) !important; color: #f87171 !important;
  font-family: var(--font) !important; font-weight: 700 !important;
  font-size: 14px !important; padding: 13px 0 !important;
  width: 100% !important; cursor: pointer !important; transition: all .2s !important;
}
button.hv-stop:hover { background: rgba(239,68,68,.18) !important; }

button.hv-snap {
  background: rgba(6,182,212,.07) !important;
  border: 1px solid rgba(6,182,212,.22) !important;
  border-radius: 8px !important; color: var(--accent3) !important;
  font-family: var(--font) !important; font-weight: 600 !important;
  font-size: 13px !important; padding: 10px 0 !important;
  width: 100% !important; cursor: pointer !important; transition: all .2s !important;
}
button.hv-snap:hover { background: rgba(6,182,212,.16) !important; }

/* ── Slider & Checkbox ─────────────────── */
.gradio-slider label, label.svelte-1b6s6xi {
  font-family: var(--font) !important; font-size: 12px !important;
  color: var(--txt2) !important; text-transform: uppercase !important;
  letter-spacing: .07em !important;
}
.gradio-checkbox label {
  font-family: var(--font) !important; font-size: 13px !important; color: var(--txt2) !important;
}

/* ── Video upload ──────────────────────── */
.gradio-video {
  border-radius: var(--r) !important;
  border: 1px dashed var(--border2) !important;
  background: var(--surface2) !important;
}

/* ── Feed image ────────────────────────── */
.hv-feed-wrap {
  background: #020408 !important;
  border: 1px solid var(--border) !important;
  border-radius: var(--r) !important;
  overflow: hidden !important;
}

/* ── Divider ───────────────────────────── */
.hv-div { height: 1px; background: var(--border); margin: 14px 0; }

/* ── Stats ─────────────────────────────── */
.hv-stats { font-family: var(--font); }
.hv-stat-grid {
  display: grid; grid-template-columns: repeat(4,1fr);
  gap: 8px; margin-bottom: 14px;
}
.hv-stat-card {
  background: var(--surface2); border: 1px solid var(--border);
  border-radius: 10px; padding: 12px 8px; text-align: center;
}
.hv-stat-val {
  font-family: var(--mono); font-size: 1.5rem;
  font-weight: 700; line-height: 1; color: #c084fc;
}
.hv-stat-val.g { color: #4ade80; }
.hv-stat-val.b { color: #60a5fa; }
.hv-stat-val.a { color: #fbbf24; }
.hv-stat-lbl {
  font-size: 9px; color: var(--txt2);
  text-transform: uppercase; letter-spacing: .1em; margin-top: 4px;
}
.hv-cls-title {
  font-size: 10px; font-weight: 700; text-transform: uppercase;
  letter-spacing: .12em; color: var(--txt2); margin-bottom: 8px;
}
.hv-cls-list { display: flex; flex-wrap: wrap; gap: 6px; }
.hv-cls-chip {
  display: inline-flex; align-items: center; gap: 5px;
  background: var(--surface2); border: 1px solid var(--border2);
  border-radius: 99px; padding: 4px 10px; font-size: 12px;
}
.hv-cls-dot { width: 7px; height: 7px; border-radius: 50%; }
.hv-cls-name { color: var(--txt2); font-family: var(--mono); }
.hv-cls-cnt  { color: var(--txt); font-weight: 700; }
.hv-cls-none {
  font-size: 12px; font-family: var(--mono); color: var(--txt2); padding: 4px 0;
}
.hv-snap-ok  { font-family: var(--mono); font-size: 11px; color: #4ade80; padding: 5px 0; }
.hv-snap-err { font-family: var(--mono); font-size: 11px; color: #f87171; padding: 5px 0; }

/* ── Footer ────────────────────────────── */
.hv-footer {
  text-align: center; padding-top: 22px;
  font-family: var(--mono); font-size: 10px;
  letter-spacing: .1em; color: var(--txt3);
}
"""

CHIP_COLORS = [
    "#7c3aed","#3b82f6","#06b6d4","#22c55e",
    "#f59e0b","#ef4444","#ec4899","#8b5cf6",
    "#14b8a6","#f97316","#6366f1","#84cc16",
]

def chip_color(cls_name: str) -> str:
    return CHIP_COLORS[abs(hash(cls_name)) % len(CHIP_COLORS)]