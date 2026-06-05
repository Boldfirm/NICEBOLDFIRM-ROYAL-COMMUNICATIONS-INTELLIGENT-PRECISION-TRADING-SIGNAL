<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Royal Intelligence — NICEBOLDFIRM Royal Communications</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;0,700;1,300;1,600&family=Bebas+Neue&family=DM+Mono:wght@300;400;500&family=Cinzel:wght@400;700;900&display=swap" rel="stylesheet">
<style>
:root {
  --void:    #04060f;
  --abyss:   #070a1a;
  --navy:    #0b0f2a;
  --gold:    #c9a84c;
  --gold2:   #e8c96a;
  --gold3:   #f5e0a0;
  --crimson: #8b1a2a;
  --jade:    #1a7a5a;
  --cream:   #f0ead8;
  --dim:     rgba(201,168,76,0.12);
  --border:  rgba(201,168,76,0.2);
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }

body {
  background: var(--void);
  color: var(--cream);
  font-family: 'Cormorant Garamond', serif;
  overflow-x: hidden;
}

/* ── NOISE OVERLAY ── */
body::before {
  content: '';
  position: fixed;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.04'/%3E%3C/svg%3E");
  pointer-events: none;
  z-index: 0;
  opacity: 0.5;
}

/* ── HEADER ── */
header {
  position: fixed;
  top: 0; left: 0; right: 0;
  z-index: 100;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 18px 60px;
  background: linear-gradient(to bottom, rgba(4,6,15,0.98), transparent);
  border-bottom: 1px solid rgba(201,168,76,0.08);
}

.logo-block { display: flex; flex-direction: column; gap: 1px; }

.logo-crown {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 9px;
  color: var(--gold);
  letter-spacing: 0.5em;
  opacity: 0.7;
}

.logo-name {
  font-family: 'Cinzel', serif;
  font-size: 17px;
  font-weight: 700;
  color: #fff;
  letter-spacing: 0.12em;
}

.logo-name span { color: var(--gold); }

.logo-sub {
  font-family: 'Cormorant Garamond', serif;
  font-size: 11px;
  color: rgba(255,255,255,0.3);
  letter-spacing: 0.2em;
  font-style: italic;
}

nav {
  display: flex;
  gap: 36px;
  align-items: center;
}

nav a {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 12px;
  color: rgba(255,255,255,0.4);
  text-decoration: none;
  letter-spacing: 0.2em;
  transition: color 0.2s;
}

nav a:hover { color: var(--gold); }

.nav-cta {
  border: 1px solid var(--gold) !important;
  color: var(--gold) !important;
  padding: 8px 22px;
  transition: all 0.3s !important;
}

.nav-cta:hover {
  background: var(--gold) !important;
  color: var(--void) !important;
}

/* ── HERO ── */
.hero {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 120px 40px 80px;
  position: relative;
  overflow: hidden;
}

/* Radial glow */
.hero::before {
  content: '';
  position: absolute;
  width: 800px; height: 800px;
  background: radial-gradient(circle, rgba(201,168,76,0.07) 0%, transparent 70%);
  top: 50%; left: 50%;
  transform: translate(-50%, -50%);
  pointer-events: none;
}

/* Diagonal grid lines */
.hero::after {
  content: '';
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(201,168,76,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(201,168,76,0.03) 1px, transparent 1px);
  background-size: 60px 60px;
  pointer-events: none;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  border: 1px solid var(--border);
  padding: 8px 20px;
  margin-bottom: 36px;
  position: relative;
  z-index: 1;
  animation: fadeDown 0.8s ease both;
}

.badge-dot {
  width: 7px; height: 7px;
  background: var(--gold);
  border-radius: 50%;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.4; transform: scale(0.7); }
}

.badge-text {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 11px;
  color: var(--gold);
  letter-spacing: 0.3em;
}

.hero-eyebrow {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 13px;
  color: rgba(201,168,76,0.6);
  letter-spacing: 0.4em;
  margin-bottom: 16px;
  position: relative; z-index: 1;
  animation: fadeDown 0.8s ease 0.1s both;
}

.hero-title {
  font-family: 'Cinzel', serif;
  font-size: clamp(44px, 8vw, 96px);
  font-weight: 900;
  line-height: 0.95;
  letter-spacing: -0.01em;
  margin-bottom: 12px;
  position: relative; z-index: 1;
  animation: fadeDown 0.8s ease 0.15s both;
}

.hero-title .line1 { color: #fff; display: block; }
.hero-title .line2 { color: var(--gold); display: block; font-style: italic; }
.hero-title .line3 {
  color: transparent;
  -webkit-text-stroke: 1px rgba(201,168,76,0.35);
  display: block;
}

.hero-desc {
  max-width: 560px;
  font-size: 20px;
  line-height: 1.65;
  color: rgba(255,255,255,0.5);
  font-style: italic;
  margin: 28px auto 48px;
  position: relative; z-index: 1;
  animation: fadeDown 0.8s ease 0.25s both;
}

.hero-desc strong { color: var(--gold2); font-style: normal; font-weight: 600; }

.hero-cta-row {
  display: flex;
  gap: 16px;
  justify-content: center;
  align-items: center;
  position: relative; z-index: 1;
  animation: fadeDown 0.8s ease 0.35s both;
}

.btn-primary {
  background: var(--gold);
  color: var(--void);
  font-family: 'Bebas Neue', sans-serif;
  font-size: 14px;
  letter-spacing: 0.25em;
  padding: 16px 44px;
  border: none;
  cursor: pointer;
  transition: all 0.3s;
  position: relative;
  overflow: hidden;
}

.btn-primary::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(45deg, transparent 30%, rgba(255,255,255,0.2) 50%, transparent 70%);
  transform: translateX(-100%);
  transition: transform 0.5s;
}

.btn-primary:hover::after { transform: translateX(100%); }
.btn-primary:hover { background: var(--gold2); transform: translateY(-2px); box-shadow: 0 12px 40px rgba(201,168,76,0.3); }

.btn-outline {
  background: transparent;
  color: rgba(255,255,255,0.6);
  font-family: 'Bebas Neue', sans-serif;
  font-size: 14px;
  letter-spacing: 0.25em;
  padding: 16px 44px;
  border: 1px solid rgba(255,255,255,0.15);
  cursor: pointer;
  transition: all 0.3s;
}

.btn-outline:hover { border-color: var(--gold); color: var(--gold); }

/* Trust row */
.hero-trust {
  margin-top: 64px;
  display: flex;
  gap: 48px;
  justify-content: center;
  align-items: center;
  position: relative; z-index: 1;
  animation: fadeDown 0.8s ease 0.45s both;
}

.trust-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.trust-val {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 32px;
  color: var(--gold);
  line-height: 1;
}

.trust-lbl {
  font-size: 11px;
  color: rgba(255,255,255,0.3);
  letter-spacing: 0.12em;
  font-family: 'DM Mono', monospace;
}

.trust-div {
  width: 1px;
  height: 40px;
  background: rgba(201,168,76,0.2);
}

@keyframes fadeDown {
  from { opacity: 0; transform: translateY(-20px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* ── LIVE TICKER ── */
.ticker-bar {
  background: var(--abyss);
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  overflow: hidden;
  padding: 10px 0;
}

.ticker-track {
  display: flex;
  gap: 0;
  animation: ticker 28s linear infinite;
  width: max-content;
}

@keyframes ticker {
  from { transform: translateX(0); }
  to   { transform: translateX(-50%); }
}

.tick {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 36px;
  border-right: 1px solid rgba(201,168,76,0.1);
  white-space: nowrap;
}

.tick-sym {
  font-family: 'DM Mono', monospace;
  font-size: 12px;
  color: rgba(255,255,255,0.6);
  letter-spacing: 0.05em;
}

.tick-price {
  font-family: 'DM Mono', monospace;
  font-size: 12px;
  color: #fff;
  font-weight: 500;
}

.tick-chg {
  font-family: 'DM Mono', monospace;
  font-size: 11px;
}

.up   { color: #2ecc71; }
.down { color: #e74c3c; }

/* ── FEATURES SECTION ── */
.section {
  padding: 100px 60px;
  max-width: 1200px;
  margin: 0 auto;
  position: relative;
}

.section-label {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 16px;
}

.sl-line { width: 40px; height: 1px; background: var(--gold); }

.sl-text {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 11px;
  color: var(--gold);
  letter-spacing: 0.4em;
}

.section-title {
  font-family: 'Cinzel', serif;
  font-size: clamp(32px, 4vw, 52px);
  font-weight: 700;
  line-height: 1.1;
  margin-bottom: 16px;
}

.section-title em { color: var(--gold); font-style: italic; }

.section-sub {
  font-size: 18px;
  color: rgba(255,255,255,0.45);
  font-style: italic;
  max-width: 540px;
  line-height: 1.6;
  margin-bottom: 64px;
}

/* Feature grid */
.feat-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2px;
}

.feat-card {
  background: var(--abyss);
  border: 1px solid var(--border);
  padding: 40px 36px;
  position: relative;
  overflow: hidden;
  transition: border-color 0.3s, transform 0.3s;
  cursor: default;
}

.feat-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0;
  width: 100%; height: 2px;
  background: linear-gradient(90deg, var(--gold), transparent);
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.4s;
}

.feat-card:hover::before { transform: scaleX(1); }
.feat-card:hover { border-color: rgba(201,168,76,0.45); transform: translateY(-4px); }

.feat-icon {
  font-size: 36px;
  margin-bottom: 20px;
  display: block;
  filter: grayscale(0.3);
}

.feat-num {
  position: absolute;
  top: 20px; right: 24px;
  font-family: 'Bebas Neue', sans-serif;
  font-size: 48px;
  color: rgba(201,168,76,0.06);
  line-height: 1;
}

.feat-title {
  font-family: 'Cinzel', serif;
  font-size: 18px;
  font-weight: 700;
  color: var(--gold2);
  margin-bottom: 12px;
  letter-spacing: 0.04em;
}

.feat-body {
  font-size: 16px;
  color: rgba(255,255,255,0.5);
  line-height: 1.7;
}

/* ── CHART DEMO ── */
.chart-section {
  background: var(--abyss);
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  padding: 80px 60px;
}

.chart-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1fr 380px;
  gap: 64px;
  align-items: center;
}

.chart-canvas-wrap {
  position: relative;
  background: var(--void);
  border: 1px solid var(--border);
  padding: 28px;
  overflow: hidden;
}

.chart-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.chart-sym {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 18px;
  color: var(--gold);
  letter-spacing: 0.15em;
}

.chart-tf {
  font-family: 'DM Mono', monospace;
  font-size: 11px;
  color: rgba(255,255,255,0.3);
  letter-spacing: 0.1em;
}

canvas#demoChart {
  width: 100%;
  height: 260px;
  display: block;
}

/* Signal overlays */
.signal-overlay {
  position: absolute;
  display: flex;
  flex-direction: column;
  gap: 3px;
  pointer-events: none;
}

.sig-buy {
  background: rgba(26,122,90,0.9);
  color: #fff;
  font-family: 'DM Mono', monospace;
  font-size: 10px;
  padding: 3px 8px;
  letter-spacing: 0.1em;
  border-left: 2px solid #2ecc71;
}

.sig-sell {
  background: rgba(139,26,42,0.9);
  color: #fff;
  font-family: 'DM Mono', monospace;
  font-size: 10px;
  padding: 3px 8px;
  letter-spacing: 0.1em;
  border-left: 2px solid #e74c3c;
}

/* Chart info panel */
.chart-info { display: flex; flex-direction: column; gap: 28px; }

.ci-title {
  font-family: 'Cinzel', serif;
  font-size: 28px;
  font-weight: 700;
  line-height: 1.2;
}

.ci-title em { color: var(--gold); font-style: italic; }

.ci-desc {
  font-size: 16px;
  color: rgba(255,255,255,0.45);
  line-height: 1.7;
  font-style: italic;
}

.signal-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.sig-row {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 16px;
  background: var(--void);
  border: 1px solid var(--border);
  position: relative;
  overflow: hidden;
}

.sig-row::after {
  content: '';
  position: absolute;
  left: 0; top: 0; bottom: 0;
  width: 3px;
}

.sig-row.bull::after { background: #2ecc71; }
.sig-row.bear::after { background: #e74c3c; }

.sr-type {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 13px;
  letter-spacing: 0.15em;
  flex-shrink: 0;
  width: 60px;
}

.bull .sr-type { color: #2ecc71; }
.bear .sr-type { color: #e74c3c; }

.sr-detail { flex: 1; }
.sr-name {
  font-family: 'DM Mono', monospace;
  font-size: 12px;
  color: rgba(255,255,255,0.7);
}

.sr-price {
  font-family: 'DM Mono', monospace;
  font-size: 11px;
  color: rgba(255,255,255,0.35);
}

.sr-conf {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 18px;
  flex-shrink: 0;
}

.bull .sr-conf { color: #2ecc71; }
.bear .sr-conf { color: #e74c3c; }

/* ── MARKET COVERAGE ── */
.markets-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 2px;
  margin-top: 56px;
}

.mkt-card {
  background: var(--abyss);
  border: 1px solid var(--border);
  padding: 32px 28px;
  text-align: center;
  transition: all 0.3s;
  cursor: default;
}

.mkt-card:hover {
  background: var(--navy);
  border-color: rgba(201,168,76,0.4);
}

.mkt-icon { font-size: 32px; margin-bottom: 14px; display: block; }

.mkt-name {
  font-family: 'Cinzel', serif;
  font-size: 15px;
  font-weight: 700;
  color: var(--gold2);
  margin-bottom: 8px;
  letter-spacing: 0.06em;
}

.mkt-pairs {
  font-family: 'DM Mono', monospace;
  font-size: 11px;
  color: rgba(255,255,255,0.3);
  line-height: 1.6;
}

/* ── COMPARISON ── */
.compare-section {
  padding: 100px 60px;
  background: var(--void);
}

.compare-inner {
  max-width: 1000px;
  margin: 0 auto;
}

.compare-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2px;
  margin-top: 56px;
}

.compare-col {
  padding: 48px 44px;
  position: relative;
  overflow: hidden;
}

.compare-col.bad {
  background: rgba(139,26,42,0.08);
  border: 1px solid rgba(139,26,42,0.2);
}

.compare-col.good {
  background: rgba(201,168,76,0.05);
  border: 1px solid rgba(201,168,76,0.3);
}

.compare-col.good::before {
  content: '★ RECOMMENDED';
  position: absolute;
  top: 16px; right: 16px;
  font-family: 'Bebas Neue', sans-serif;
  font-size: 10px;
  color: var(--gold);
  letter-spacing: 0.25em;
  background: rgba(201,168,76,0.1);
  padding: 4px 10px;
  border: 1px solid rgba(201,168,76,0.2);
}

.col-title {
  font-family: 'Cinzel', serif;
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 28px;
  padding-bottom: 16px;
  border-bottom: 1px solid;
}

.bad  .col-title { color: rgba(231,76,60,0.7); border-color: rgba(231,76,60,0.15); }
.good .col-title { color: var(--gold2); border-color: rgba(201,168,76,0.2); }

.compare-list { list-style: none; display: flex; flex-direction: column; gap: 14px; }

.compare-list li {
  display: flex;
  gap: 12px;
  font-size: 16px;
  line-height: 1.5;
  color: rgba(255,255,255,0.55);
}

.compare-list li::before {
  flex-shrink: 0;
  margin-top: 1px;
}

.bad  .compare-list li::before { content: '✗'; color: rgba(231,76,60,0.6); font-weight: 700; }
.good .compare-list li::before { content: '✓'; color: var(--gold); font-weight: 700; }

.good .compare-list li { color: rgba(255,255,255,0.7); }

/* ── FREE TRIAL ── */
.trial-section {
  padding: 120px 60px;
  text-align: center;
  position: relative;
  overflow: hidden;
}

.trial-section::before {
  content: 'ROYAL';
  position: absolute;
  font-family: 'Cinzel', serif;
  font-size: 300px;
  font-weight: 900;
  color: rgba(201,168,76,0.02);
  top: 50%; left: 50%;
  transform: translate(-50%, -50%);
  pointer-events: none;
  white-space: nowrap;
}

.trial-label {
  display: inline-block;
  border: 1px solid var(--border);
  padding: 8px 24px;
  font-family: 'Bebas Neue', sans-serif;
  font-size: 11px;
  color: var(--gold);
  letter-spacing: 0.4em;
  margin-bottom: 28px;
}

.trial-title {
  font-family: 'Cinzel', serif;
  font-size: clamp(32px, 5vw, 64px);
  font-weight: 900;
  line-height: 1.1;
  margin-bottom: 20px;
}

.trial-title em { color: var(--gold); font-style: italic; }

.trial-sub {
  font-size: 19px;
  color: rgba(255,255,255,0.4);
  font-style: italic;
  max-width: 500px;
  margin: 0 auto 48px;
  line-height: 1.6;
}

.trial-features {
  display: flex;
  justify-content: center;
  gap: 40px;
  margin-bottom: 52px;
  flex-wrap: wrap;
}

.tf-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 16px;
  color: rgba(255,255,255,0.55);
}

.tf-check {
  width: 20px; height: 20px;
  background: rgba(201,168,76,0.15);
  border: 1px solid rgba(201,168,76,0.3);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--gold);
  font-size: 12px;
  flex-shrink: 0;
}

.trial-cta {
  display: flex;
  gap: 14px;
  justify-content: center;
  align-items: center;
  flex-wrap: wrap;
}

.btn-royal {
  background: linear-gradient(135deg, var(--gold), #8b6914);
  color: var(--void);
  font-family: 'Cinzel', serif;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.2em;
  padding: 18px 52px;
  border: none;
  cursor: pointer;
  transition: all 0.3s;
  position: relative;
  overflow: hidden;
}

.btn-royal:hover {
  transform: translateY(-3px);
  box-shadow: 0 20px 60px rgba(201,168,76,0.35);
}

.trial-note {
  margin-top: 20px;
  font-size: 13px;
  color: rgba(255,255,255,0.25);
  font-style: italic;
  letter-spacing: 0.05em;
}

/* ── FOOTER ── */
footer {
  background: var(--abyss);
  border-top: 1px solid var(--border);
  padding: 60px;
}

.footer-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 2fr 1fr 1fr;
  gap: 60px;
}

.footer-brand-name {
  font-family: 'Cinzel', serif;
  font-size: 20px;
  font-weight: 700;
  color: #fff;
  margin-bottom: 12px;
  letter-spacing: 0.1em;
}

.footer-brand-name span { color: var(--gold); }

.footer-desc {
  font-size: 14px;
  color: rgba(255,255,255,0.3);
  line-height: 1.8;
  font-style: italic;
  max-width: 320px;
}

.footer-col-title {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 11px;
  color: var(--gold);
  letter-spacing: 0.35em;
  margin-bottom: 18px;
}

.footer-links { list-style: none; display: flex; flex-direction: column; gap: 10px; }
.footer-links a {
  font-size: 14px;
  color: rgba(255,255,255,0.35);
  text-decoration: none;
  transition: color 0.2s;
  letter-spacing: 0.03em;
}
.footer-links a:hover { color: var(--gold); }

.footer-bottom {
  max-width: 1200px;
  margin: 40px auto 0;
  padding-top: 28px;
  border-top: 1px solid rgba(201,168,76,0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.footer-copy { font-size: 12px; color: rgba(255,255,255,0.2); letter-spacing: 0.05em; }
.footer-seal { font-family: 'Bebas Neue', sans-serif; font-size: 11px; color: var(--gold); letter-spacing: 0.2em; opacity: 0.4; }

/* ── SCROLL REVEAL ── */
.reveal {
  opacity: 0;
  transform: translateY(32px);
  transition: opacity 0.7s ease, transform 0.7s ease;
}
.reveal.visible { opacity: 1; transform: translateY(0); }

/* ── RESPONSIVE ── */
@media (max-width: 900px) {
  header { padding: 16px 24px; }
  nav { display: none; }
  .section, .compare-section, .trial-section { padding: 60px 24px; }
  .chart-section { padding: 60px 24px; }
  .feat-grid { grid-template-columns: 1fr; }
  .markets-grid { grid-template-columns: 1fr 1fr; }
  .chart-inner { grid-template-columns: 1fr; }
  .compare-grid { grid-template-columns: 1fr; }
  .footer-inner { grid-template-columns: 1fr; }
  .hero-trust { gap: 24px; flex-wrap: wrap; }
  .trust-div { display: none; }
}
</style>
</head>
<body>

<!-- ── HEADER ── -->
<header>
  <div class="logo-block">
    <div class="logo-crown">✦ Est. Royal Authority ✦</div>
    <div class="logo-name">NICE<span>BOLD</span>FIRM <span style="color:rgba(255,255,255,0.2)">|</span> Royal Communications</div>
    <div class="logo-sub">Intelligence · Authority · Precision</div>
  </div>
  <nav>
    <a href="#">Signals</a>
    <a href="#">Markets</a>
    <a href="#">Technology</a>
    <a href="#">Research</a>
    <a href="#" class="nav-cta">Begin Free Trial</a>
  </nav>
</header>

<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-badge">
    <div class="badge-dot"></div>
    <div class="badge-text">Live Signals Active — All Markets</div>
  </div>
  <div class="hero-eyebrow">Royal Intelligence Trading System</div>
  <h1 class="hero-title">
    <span class="line1">AI Machine</span>
    <span class="line2">Learning-Driven</span>
    <span class="line3">Precision Signals</span>
  </h1>
  <p class="hero-desc">
    <strong>Intelligently generating high-precision trading signals</strong> across
    Stocks, Cryptocurrencies, Forex, and Commodities — with zero programming required.
  </p>
  <div class="hero-cta-row">
    <button class="btn-primary">Begin 7-Day Free Trial</button>
    <button class="btn-outline">View Live Signals</button>
  </div>
  <div class="hero-trust">
    <div class="trust-item">
      <div class="trust-val">10×</div>
      <div class="trust-lbl">Signal Precision</div>
    </div>
    <div class="trust-div"></div>
    <div class="trust-item">
      <div class="trust-val">4</div>
      <div class="trust-lbl">Asset Classes</div>
    </div>
    <div class="trust-div"></div>
    <div class="trust-item">
      <div class="trust-val">ZERO</div>
      <div class="trust-lbl">Coding Required</div>
    </div>
    <div class="trust-div"></div>
    <div class="trust-item">
      <div class="trust-val">7</div>
      <div class="trust-lbl">Day Free Trial</div>
    </div>
  </div>
</section>

<!-- ── TICKER ── -->
<div class="ticker-bar">
  <div class="ticker-track" id="ticker"></div>
</div>

<!-- ── FEATURES ── -->
<section class="section reveal">
  <div class="section-label">
    <div class="sl-line"></div>
    <div class="sl-text">Core Capabilities</div>
  </div>
  <h2 class="section-title">Built for the <em>Serious</em> Trader</h2>
  <p class="section-sub">Every feature engineered for consistency, speed, and sovereign-grade reliability.</p>

  <div class="feat-grid">
    <div class="feat-card">
      <span class="feat-num">01</span>
      <span class="feat-icon">🧠</span>
      <div class="feat-title">AI Machine Learning Engine</div>
      <div class="feat-body">XGBoost classifier trained on years of multi-market historical data. Continuously learns from signal outcomes to sharpen precision over time.</div>
    </div>
    <div class="feat-card">
      <span class="feat-num">02</span>
      <span class="feat-icon">📡</span>
      <div class="feat-title">High-Precision Signal Generation</div>
      <div class="feat-body">Signals generated from 12-feature market context vectors including structure, momentum, session timing, and volatility regime — not simple indicators.</div>
    </div>
    <div class="feat-card">
      <span class="feat-num">03</span>
      <span class="feat-icon">🌍</span>
      <div class="feat-title">Full Market Coverage</div>
      <div class="feat-body">Stocks, Cryptocurrencies, Forex, and Commodities — a single intelligence layer serving all asset classes from one unified platform.</div>
    </div>
    <div class="feat-card">
      <span class="feat-num">04</span>
      <span class="feat-icon">⚡</span>
      <div class="feat-title">Zero Programming Threshold</div>
      <div class="feat-body">No coding skills required. The system presents ready-to-act signals with confidence scores, entry levels, and risk parameters — fully interpreted.</div>
    </div>
    <div class="feat-card">
      <span class="feat-num">05</span>
      <span class="feat-icon">🛡️</span>
      <div class="feat-title">Intelligent Risk Management</div>
      <div class="feat-body">Every signal arrives with calculated stop-loss and take-profit levels. Dynamic position sizing, daily loss limits, and volatility trailing stops built-in.</div>
    </div>
    <div class="feat-card">
      <span class="feat-num">06</span>
      <span class="feat-icon">👑</span>
      <div class="feat-title">Royal-Grade Stability</div>
      <div class="feat-body">Engineered for efficiency and consistency. Noise filtration eliminates false entries. Session-aware execution prevents trading in low-liquidity conditions.</div>
    </div>
  </div>
</section>

<!-- ── CHART DEMO ── -->
<div class="chart-section reveal">
  <div class="chart-inner">
    <div>
      <div class="section-label" style="margin-bottom:12px;">
        <div class="sl-line"></div>
        <div class="sl-text">Live Intelligence</div>
      </div>
      <div class="chart-canvas-wrap">
        <div class="chart-header-row">
          <div>
            <div class="chart-sym">XAUUSD</div>
            <div class="chart-tf">H1 · LIVE SIGNALS</div>
          </div>
          <div style="display:flex;gap:16px;align-items:center;">
            <div style="font-family:'DM Mono',monospace;font-size:13px;color:#2ecc71;">▲ 2,348.40</div>
            <div style="font-family:'DM Mono',monospace;font-size:11px;color:rgba(255,255,255,0.3);">+0.62%</div>
          </div>
        </div>
        <canvas id="demoChart"></canvas>
      </div>
    </div>
    <div class="chart-info">
      <div>
        <h3 class="ci-title">Active <em>Signals</em></h3>
        <p class="ci-desc">AI-evaluated setups with confidence scoring from the embedded intelligence model.</p>
      </div>
      <div class="signal-list">
        <div class="sig-row bull">
          <div class="sr-type">BUY</div>
          <div class="sr-detail">
            <div class="sr-name">OB Bullish — XAUUSD</div>
            <div class="sr-price">Entry 2,338.50 · SL 2,303.50 · TP 2,478.50</div>
          </div>
          <div class="sr-conf">87%</div>
        </div>
        <div class="sig-row bear">
          <div class="sr-type">SELL</div>
          <div class="sr-detail">
            <div class="sr-name">BOS Bearish — EURUSD</div>
            <div class="sr-price">Entry 1.0842 · SL 1.0912 · TP 1.0562</div>
          </div>
          <div class="sr-conf">79%</div>
        </div>
        <div class="sig-row bull">
          <div class="sr-type">BUY</div>
          <div class="sr-detail">
            <div class="sr-name">FVG Fill — NAS100</div>
            <div class="sr-price">Entry 17,820 · SL 17,540 · TP 18,940</div>
          </div>
          <div class="sr-conf">73%</div>
        </div>
        <div class="sig-row bear">
          <div class="sr-type">SELL</div>
          <div class="sr-detail">
            <div class="sr-name">OB Bearish — BTCUSD</div>
            <div class="sr-price">Entry 68,240 · SL 71,040 · TP 57,040</div>
          </div>
          <div class="sr-conf">81%</div>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- ── MARKETS ── -->
<section class="section reveal">
  <div class="section-label">
    <div class="sl-line"></div>
    <div class="sl-text">Market Coverage</div>
  </div>
  <h2 class="section-title"><em>Full Spectrum</em> Intelligence</h2>
  <p class="section-sub">One unified AI system. Every major market. Total coverage.</p>

  <div class="markets-grid">
    <div class="mkt-card">
      <span class="mkt-icon">📈</span>
      <div class="mkt-name">Stocks</div>
      <div class="mkt-pairs">AAPL · TSLA · NVDA<br>AMZN · MSFT · META</div>
    </div>
    <div class="mkt-card">
      <span class="mkt-icon">₿</span>
      <div class="mkt-name">Crypto</div>
      <div class="mkt-pairs">BTCUSD · ETHUSD<br>SOLUSD · BNBUSD</div>
    </div>
    <div class="mkt-card">
      <span class="mkt-icon">💱</span>
      <div class="mkt-name">Forex</div>
      <div class="mkt-pairs">EURUSD · GBPUSD<br>USDJPY · XAUUSD</div>
    </div>
    <div class="mkt-card">
      <span class="mkt-icon">🛢️</span>
      <div class="mkt-name">Commodities</div>
      <div class="mkt-pairs">XAUUSD · XAGUSD<br>USOIL · UKOIL</div>
    </div>
  </div>
</section>

<!-- ── COMPARISON ── -->
<div class="compare-section reveal">
  <div class="compare-inner">
    <div class="section-label">
      <div class="sl-line"></div>
      <div class="sl-text">The Difference</div>
    </div>
    <h2 class="section-title">Ordinary Tools vs <em>Royal Intelligence</em></h2>

    <div class="compare-grid">
      <div class="compare-col bad">
        <div class="col-title">Ordinary Signal Tools</div>
        <ul class="compare-list">
          <li>Inefficient — reactive, lagging indicators</li>
          <li>Repetitive false entries, excessive noise</li>
          <li>No context — ignores market structure</li>
          <li>Fixed rules with no adaptive learning</li>
          <li>No risk parameters provided with signals</li>
          <li>Triggers in every session regardless of liquidity</li>
          <li>Opaque — no reasoning behind each signal</li>
        </ul>
      </div>
      <div class="compare-col good">
        <div class="col-title">Royal Intelligence System</div>
        <ul class="compare-list">
          <li>AI-driven: trained on historical outcomes, not rules</li>
          <li>High-precision — noise filtered before signal fires</li>
          <li>Structure-aware: OB, FVG, BOS context built-in</li>
          <li>XGBoost model continuously improves on new data</li>
          <li>Full SL, TP, and position size with every signal</li>
          <li>Session-filtered: London & NY execution windows only</li>
          <li>Confidence score displayed — you know why it fired</li>
        </ul>
      </div>
    </div>
  </div>
</div>

<!-- ── FREE TRIAL ── -->
<section class="trial-section reveal">
  <div class="trial-label">✦ Zero Cost Entry ✦</div>
  <h2 class="trial-title">
    Zero-Cost <em>7-Day Trial</em><br>Experience the Difference
  </h2>
  <p class="trial-sub">Stability, efficiency, and precision — from day one. No credit card required.</p>

  <div class="trial-features">
    <div class="tf-item"><div class="tf-check">✓</div>All markets unlocked</div>
    <div class="tf-item"><div class="tf-check">✓</div>Full AI signal access</div>
    <div class="tf-item"><div class="tf-check">✓</div>Zero programming needed</div>
    <div class="tf-item"><div class="tf-check">✓</div>Risk management included</div>
  </div>

  <div class="trial-cta">
    <button class="btn-royal">Begin Your 7-Day Trial — Free</button>
  </div>
  <div class="trial-note">No commitment. Cancel any time. Full access from day one.</div>
</section>

<!-- ── FOOTER ── -->
<footer>
  <div class="footer-inner">
    <div>
      <div class="footer-brand-name">NICE<span>BOLD</span>FIRM Royal Communications</div>
      <p class="footer-desc">A premier intelligence publication and trading technology house serving serious practitioners across global financial markets.</p>
    </div>
    <div>
      <div class="footer-col-title">Platform</div>
      <ul class="footer-links">
        <li><a href="#">Live Signals</a></li>
        <li><a href="#">Market Coverage</a></li>
        <li><a href="#">AI Technology</a></li>
        <li><a href="#">Risk System</a></li>
        <li><a href="#">Free Trial</a></li>
      </ul>
    </div>
    <div>
      <div class="footer-col-title">Research</div>
      <ul class="footer-links">
        <li><a href="#">SMC Analysis</a></li>
        <li><a href="#">Algo Trading Lab</a></li>
        <li><a href="#">Strategy Archive</a></li>
        <li><a href="#">Contributors</a></li>
        <li><a href="#">Editorial Policy</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="footer-copy">© 2026 NICEBOLDFIRM Royal Communications. All rights reserved.</div>
    <div class="footer-seal">✦ Intelligence · Authority · Precision ✦</div>
  </div>
</footer>

<script>
// ── TICKER DATA ──
const tickers = [
  { sym:'XAUUSD', price:'2,348.40', chg:'+0.62%', up:true },
  { sym:'BTCUSD', price:'68,240.00', chg:'-1.14%', up:false },
  { sym:'EURUSD', price:'1.0842', chg:'+0.23%', up:true },
  { sym:'NAS100', price:'17,820.5', chg:'+0.88%', up:true },
  { sym:'GBPUSD', price:'1.2634', chg:'-0.31%', up:false },
  { sym:'XAGUSD', price:'29.14', chg:'+1.02%', up:true },
  { sym:'USDJPY', price:'156.42', chg:'+0.44%', up:true },
  { sym:'ETHUSD', price:'3,618.20', chg:'+2.11%', up:true },
  { sym:'US30',   price:'38,940', chg:'-0.19%', up:false },
  { sym:'USOIL',  price:'78.42', chg:'+0.77%', up:true },
];

const track = document.getElementById('ticker');
const all   = [...tickers, ...tickers]; // duplicate for seamless loop
all.forEach(t => {
  const el = document.createElement('div');
  el.className = 'tick';
  el.innerHTML = `<span class="tick-sym">${t.sym}</span><span class="tick-price">${t.price}</span><span class="tick-chg ${t.up?'up':'down'}">${t.chg}</span>`;
  track.appendChild(el);
});

// ── CHART ──
const canvas = document.getElementById('demoChart');
const ctx    = canvas.getContext('2d');

function resize() {
  canvas.width  = canvas.offsetWidth * devicePixelRatio;
  canvas.height = canvas.offsetHeight * devicePixelRatio;
  ctx.scale(devicePixelRatio, devicePixelRatio);
}

function genPriceSeries(n, start, vol) {
  const p = [start];
  for(let i = 1; i < n; i++) {
    const drift = (Math.random() - 0.46) * vol;
    p.push(Math.max(p[i-1] + drift, start * 0.85));
  }
  return p;
}

function drawChart() {
  const W = canvas.offsetWidth, H = canvas.offsetHeight;
  ctx.clearRect(0, 0, W, H);

  const n      = 60;
  const prices = genPriceSeries(n, 2300, 12);
  const minP   = Math.min(...prices) - 20;
  const maxP   = Math.max(...prices) + 20;
  const range  = maxP - minP;

  const toX = i => (i / (n-1)) * W;
  const toY = p => H - ((p - minP) / range) * H;

  // Grid lines
  ctx.strokeStyle = 'rgba(201,168,76,0.05)';
  ctx.lineWidth   = 1;
  for(let i = 0; i <= 4; i++) {
    const y = (i / 4) * H;
    ctx.beginPath();
    ctx.moveTo(0, y); ctx.lineTo(W, y);
    ctx.stroke();
  }

  // Gradient fill
  const grad = ctx.createLinearGradient(0, 0, 0, H);
  grad.addColorStop(0, 'rgba(201,168,76,0.15)');
  grad.addColorStop(1, 'rgba(201,168,76,0)');
  ctx.beginPath();
  ctx.moveTo(toX(0), toY(prices[0]));
  prices.forEach((p, i) => ctx.lineTo(toX(i), toY(p)));
  ctx.lineTo(W, H); ctx.lineTo(0, H);
  ctx.closePath();
  ctx.fillStyle = grad;
  ctx.fill();

  // Line
  ctx.beginPath();
  ctx.moveTo(toX(0), toY(prices[0]));
  prices.forEach((p, i) => ctx.lineTo(toX(i), toY(p)));
  ctx.strokeStyle = '#c9a84c';
  ctx.lineWidth   = 2;
  ctx.lineJoin    = 'round';
  ctx.stroke();

  // Signal dots
  const signals = [
    { i: 8,  dir: 'buy'  },
    { i: 22, dir: 'sell' },
    { i: 38, dir: 'buy'  },
    { i: 52, dir: 'sell' },
  ];
  signals.forEach(s => {
    const x = toX(s.i), y = toY(prices[s.i]);
    const color = s.dir === 'buy' ? '#2ecc71' : '#e74c3c';
    ctx.beginPath();
    ctx.arc(x, y, 5, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.fill();
    ctx.strokeStyle = '#fff';
    ctx.lineWidth   = 1.5;
    ctx.stroke();
    // Label
    ctx.fillStyle   = color;
    ctx.font        = `bold 10px 'DM Mono', monospace`;
    ctx.textAlign   = 'center';
    ctx.fillText(s.dir.toUpperCase(), x, y + (s.dir==='buy' ? 18 : -10));
  });
}

window.addEventListener('resize', () => { resize(); drawChart(); });
resize();
drawChart();
setInterval(() => { resize(); drawChart(); }, 4000);

// ── SCROLL REVEAL ──
const obs = new IntersectionObserver(entries => {
  entries.forEach(e => { if(e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.1 });
document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
</script>
</body>
</html>
