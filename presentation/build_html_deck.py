# -*- coding: utf-8 -*-
"""
Master Executive 10-Slide Anti-Slop Presentation Builder
PT Barito Renewables Energy Tbk (BREN) — Evaluasi Investasi PLTP Hamiding 60 MW s.d. 130 MW
Architecture: Exhibit-Dominant (~62% Visual / ~38% Side Panel), Strict Zero-Colon, 16:9 Vertical Centration
"""

import os
import re

OUTPUT_HTML = r"e:\mankeu\TUGAS4\presentation\index.html"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>BREN — Evaluasi Investasi PLTP WKP Hamiding | Master Executive Presentation</title>
  
  <!-- Typographic Triad: Space Grotesk, Plus Jakarta Sans, JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">

  <style>
    :root {
      /* Surface Tokens */
      --bg-stage: #e5e0d8;
      --bg-canvas: #f3efe8;
      --card-bg: #ffffff;
      --card-tint: rgba(243, 239, 232, 0.75);
      --card-hero-navy: #0e1c4f;
      --card-hero-navy-dark: #081236;
      --card-hero-navy-subtle: #14255d;
      
      /* Ink Tokens */
      --text-primary: #0e1c4f;
      --text-prose: #334155;
      --text-muted: #64748b;
      --text-inverse: #ffffff;
      --text-inverse-muted: #94a3b8;
      
      /* Accents */
      --accent-cyan: #0070ba;
      --accent-navy: #0e1c4f;
      --accent-amber: #c5832b;
      --accent-amber-light: #fff8eb;
      --accent-emerald: #0d8253;
      --accent-emerald-light: #e6f7ef;
      --accent-crimson: #a82323;
      --accent-crimson-light: #fbebee;
      
      /* Firm Projector-Safe Borders & Shadows */
      --border-card: 1.5px solid #cbd5e1;
      --border-card-subtle: 1px solid rgba(14, 28, 79, 0.12);
      --border-navy: 1.5px solid rgba(255, 255, 255, 0.20);
      --card-shadow: 0 4px 16px rgba(14, 28, 79, 0.06);
      --card-hero-shadow: 0 16px 36px rgba(14, 28, 79, 0.20);
      --border-radius: 10px;
      --border-radius-sm: 6px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html, body {
      width: 100%;
      height: 100%;
      background-color: var(--bg-stage);
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: var(--text-prose);
      overflow: hidden;
      -webkit-font-smoothing: antialiased;
    }

    /* VIEWPORT STAGE & AUTO-SCALER */
    #viewport-stage {
      width: 100vw;
      height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      background: radial-gradient(circle at center, #ede8e0 0%, #d8d1c5 100%);
    }

    #stage-container {
      width: 1920px;
      height: 1080px;
      transform-origin: center center;
      position: relative;
      box-shadow: 0 25px 80px rgba(0, 0, 0, 0.25);
    }

    /* SLIDE CANVAS (1920 x 1080 px Fixed Stage) */
    .slide-canvas {
      width: 1920px;
      height: 1080px;
      position: absolute;
      top: 0;
      left: 0;
      background-color: var(--bg-canvas);
      background-image: 
        radial-gradient(circle at 10% 12%, rgba(250, 238, 205, 0.45) 0%, transparent 45%),
        radial-gradient(circle at 90% 88%, rgba(218, 210, 196, 0.35) 0%, transparent 45%);
      background-size: 100% 100%;
      overflow: hidden;
      padding: 38px 56px 30px 56px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
      transition: opacity 0.25s ease, visibility 0.25s ease;
    }

    .slide-canvas.active {
      opacity: 1;
      visibility: visible;
      pointer-events: auto;
      z-index: 10;
    }

    /* DUAL RAILS */
    .slide-header {
      width: 100%;
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
    }

    .header-top-rail {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 6px;
      border-bottom: 1px solid rgba(14, 28, 79, 0.12);
    }

    .kicker-tag {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      color: var(--accent-cyan);
    }

    .header-context {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .action-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 29px;
      font-weight: 700;
      line-height: 1.24;
      color: var(--text-primary);
      margin-top: 8px;
      margin-bottom: 8px;
      letter-spacing: -0.025em;
    }

    /* ACTIVE STAGE ARCHITECTURE (SPLIT 62% EXHIBIT / 38% SIDE PANEL) */
    .active-stage {
      flex: 1;
      display: flex;
      gap: 22px;
      margin: 8px 0 12px 0;
      min-height: 0;
    }

    .exhibit-col {
      flex: 1.62;
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
    }

    .panel-col {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
    }

    /* BENTO CARD ARCHITECTURE */
    .bento-card {
      background: var(--card-bg);
      border: var(--border-card);
      border-radius: var(--border-radius);
      box-shadow: var(--card-shadow);
      padding: 22px 24px;
      display: flex;
      flex-direction: column;
      position: relative;
      overflow: hidden;
    }

    .bento-card.card-navy {
      background: var(--card-hero-navy);
      color: var(--text-inverse);
      border: var(--border-navy);
      box-shadow: var(--card-hero-shadow);
    }

    .card-kicker {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 10.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.10em;
      color: var(--accent-cyan);
      margin-bottom: 4px;
    }

    .card-navy .card-kicker {
      color: #7dd3fc;
    }

    .card-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 18px;
      font-weight: 700;
      line-height: 1.25;
      color: var(--text-primary);
      margin-bottom: 10px;
      letter-spacing: -0.02em;
    }

    .card-navy .card-title {
      color: var(--text-inverse);
    }

    .card-prose {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 14px;
      line-height: 1.55;
      color: var(--text-prose);
      margin-bottom: 10px;
    }

    .card-navy .card-prose {
      color: #cbd5e1;
    }

    /* STAT DISPLAY CALLOUT */
    .stat-callout {
      display: flex;
      flex-direction: column;
      margin-bottom: 10px;
    }

    .stat-number {
      font-family: 'JetBrains Mono', monospace;
      font-size: 46px;
      font-weight: 700;
      line-height: 1.05;
      color: var(--text-primary);
      letter-spacing: -0.04em;
    }

    .stat-number.text-emerald { color: var(--accent-emerald); }
    .stat-number.text-crimson { color: var(--accent-crimson); }
    .stat-number.text-cyan { color: var(--accent-cyan); }
    .stat-number.text-amber { color: var(--accent-amber); }
    
    .card-navy .stat-number { color: #ffffff; }
    .card-navy .stat-number.text-emerald { color: #34d399; }
    .card-navy .stat-number.text-amber { color: #fbbf24; }
    .card-navy .stat-number.text-cyan { color: #38bdf8; }

    .stat-label {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 11.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-muted);
      margin-top: 4px;
    }

    .card-navy .stat-label {
      color: #94a3b8;
    }

    /* KEY-VALUE ROW (ZERO COLON) */
    .kv-list {
      display: flex;
      flex-direction: column;
      gap: 7px;
      margin: 8px 0;
    }

    .kv-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 7px 11px;
      background: #f8fafc;
      border-radius: var(--border-radius-sm);
      border-left: 3px solid var(--accent-cyan);
      font-size: 13.5px;
    }

    .card-navy .kv-row {
      background: rgba(255, 255, 255, 0.06);
      border-left-color: #38bdf8;
    }

    .kv-key {
      font-weight: 600;
      color: var(--text-primary);
    }

    .card-navy .kv-key {
      color: #f1f5f9;
    }

    .kv-val {
      font-family: 'JetBrains Mono', monospace;
      font-weight: 700;
      color: var(--text-prose);
      text-align: right;
    }

    .card-navy .kv-val {
      color: #e2e8f0;
    }

    /* PILL BADGES */
    .pill-group {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 8px;
    }

    .pill-badge {
      display: inline-flex;
      align-items: center;
      padding: 4px 10px;
      border-radius: 16px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      font-weight: 700;
      background: #f1f5f9;
      color: var(--text-primary);
      border: 1px solid #cbd5e1;
    }

    .pill-badge.pill-emerald {
      background: var(--accent-emerald-light);
      color: var(--accent-emerald);
      border-color: rgba(13, 130, 83, 0.35);
    }

    .pill-badge.pill-crimson {
      background: var(--accent-crimson-light);
      color: var(--accent-crimson);
      border-color: rgba(168, 35, 35, 0.35);
    }

    .pill-badge.pill-amber {
      background: var(--accent-amber-light);
      color: var(--accent-amber);
      border-color: rgba(197, 131, 43, 0.35);
    }

    .card-navy .pill-badge {
      background: rgba(255, 255, 255, 0.12);
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.22);
    }

    /* TABLES (ZERO COLON, PROJECTOR HIGH CONTRAST) */
    .data-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 13.5px;
      margin: 6px 0;
    }

    .data-table th {
      font-family: 'Space Grotesk', sans-serif;
      font-weight: 700;
      font-size: 11.5px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      text-align: left;
      padding: 8px 10px;
      background: #e2e8f0;
      color: var(--text-primary);
      border-bottom: 2px solid #94a3b8;
    }

    .data-table td {
      padding: 8px 10px;
      border-bottom: 1px solid #cbd5e1;
      color: var(--text-prose);
      font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .data-table td.cell-mono {
      font-family: 'JetBrains Mono', monospace;
      font-weight: 600;
    }

    .data-table tr:last-child td {
      border-bottom: none;
    }

    /* CALLOUT BOX */
    .callout-box {
      border-radius: var(--border-radius-sm);
      padding: 10px 14px;
      font-size: 13px;
      line-height: 1.48;
      margin-top: auto;
      border: 1px solid #cbd5e1;
      background: #f8fafc;
    }

    .callout-box.callout-emerald {
      background: var(--accent-emerald-light);
      border-color: rgba(13, 130, 83, 0.35);
      color: #065f46;
    }

    .callout-box.callout-crimson {
      background: var(--accent-crimson-light);
      border-color: rgba(168, 35, 35, 0.35);
      color: #991b1b;
    }

    .card-navy .callout-box {
      background: rgba(255, 255, 255, 0.08);
      border-color: rgba(255, 255, 255, 0.18);
      color: #f1f5f9;
    }

    /* BOTTOM WATERMARK RAIL */
    .slide-footer {
      width: 100%;
      height: 32px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-top: 1px solid rgba(14, 28, 79, 0.12);
      padding-top: 6px;
      flex-shrink: 0;
    }

    .deck-identifier {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      letter-spacing: 0.02em;
    }

    .slide-counter {
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px;
      font-weight: 700;
      color: var(--text-primary);
      letter-spacing: 0.05em;
    }

    /* FLOATING CONTROLS */
    #deck-controls {
      position: fixed;
      bottom: 22px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(14, 28, 79, 0.94);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.22);
      border-radius: 40px;
      padding: 7px 18px;
      display: flex;
      align-items: center;
      gap: 14px;
      z-index: 1000;
      box-shadow: 0 12px 36px rgba(0, 0, 0, 0.30);
      transition: opacity 0.3s ease, transform 0.3s ease;
    }

    #deck-controls.controls-hidden {
      opacity: 0.12;
      transform: translateX(-50%) translateY(10px);
    }

    #deck-controls:hover {
      opacity: 1;
      transform: translateX(-50%) translateY(0);
    }

    .ctrl-btn {
      background: transparent;
      border: none;
      color: #ffffff;
      font-family: 'Space Grotesk', sans-serif;
      font-size: 13px;
      font-weight: 700;
      padding: 6px 12px;
      border-radius: 20px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .ctrl-btn:hover {
      background: rgba(255, 255, 255, 0.2);
    }

    .ctrl-indicator {
      font-family: 'JetBrains Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      color: #38bdf8;
      min-width: 68px;
      text-align: center;
    }

    .dot-indicators {
      display: flex;
      gap: 6px;
      align-items: center;
    }

    .dot-btn {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.3);
      border: none;
      cursor: pointer;
    }

    .dot-btn.active {
      background: #38bdf8;
      transform: scale(1.35);
    }

    /* PRINT STYLES FOR PLAYWRIGHT VECTOR PDF */
    @media print {
      body, html {
        background: transparent !important;
        overflow: visible !important;
        width: 1920px !important;
        height: auto !important;
      }

      #viewport-stage {
        display: block !important;
        background: transparent !important;
        width: 1920px !important;
        height: auto !important;
      }

      #stage-container {
        transform: none !important;
        box-shadow: none !important;
        width: 1920px !important;
        height: auto !important;
      }

      #deck-controls {
        display: none !important;
      }

      .slide-canvas {
        position: relative !important;
        display: flex !important;
        opacity: 1 !important;
        visibility: visible !important;
        page-break-after: always !important;
        break-after: page !important;
        width: 1920px !important;
        height: 1080px !important;
        margin: 0 !important;
        top: auto !important;
        left: auto !important;
      }

      @page {
        size: 1920px 1080px;
        margin: 0;
      }
    }
  </style>
</head>
<body>

<div id="viewport-stage">
  <div id="stage-container">
    {SLIDES_HTML}
  </div>
</div>

<div id="deck-controls">
  <button class="ctrl-btn" id="prev-btn" title="Previous Slide (← / PageUp)">← Prev</button>
  <div class="dot-indicators" id="dots-container"></div>
  <span class="ctrl-indicator" id="slide-num-indicator">01 / 10</span>
  <button class="ctrl-btn" id="next-btn" title="Next Slide (→ / Space / PageDown)">Next →</button>
  <button class="ctrl-btn" id="fs-btn" title="Fullscreen (F)">⛶ Fullscreen</button>
</div>

<script>
  let currentSlide = 0;
  const slides = document.querySelectorAll('.slide-canvas');
  const totalSlides = slides.length;
  const indicator = document.getElementById('slide-num-indicator');
  const dotsContainer = document.getElementById('dots-container');
  const stage = document.getElementById('stage-container');

  for (let i = 0; i < totalSlides; i++) {
    const dot = document.createElement('button');
    dot.className = 'dot-btn' + (i === 0 ? ' active' : '');
    dot.setAttribute('title', 'Slide ' + (i + 1));
    dot.addEventListener('click', () => goToSlide(i));
    dotsContainer.appendChild(dot);
  }
  const dots = dotsContainer.querySelectorAll('.dot-btn');

  function updateSlide(index) {
    if (index < 0) index = 0;
    if (index >= totalSlides) index = totalSlides - 1;
    currentSlide = index;
    slides.forEach((s, idx) => {
      s.classList.toggle('active', idx === currentSlide);
    });
    dots.forEach((d, idx) => {
      d.classList.toggle('active', idx === currentSlide);
    });
    indicator.textContent = String(currentSlide + 1).padStart(2, '0') + ' / ' + String(totalSlides).padStart(2, '0');
  }

  function nextSlide() {
    if (currentSlide < totalSlides - 1) updateSlide(currentSlide + 1);
  }

  function prevSlide() {
    if (currentSlide > 0) updateSlide(currentSlide - 1);
  }

  function goToSlide(idx) {
    updateSlide(idx);
  }

  document.getElementById('next-btn').addEventListener('click', nextSlide);
  document.getElementById('prev-btn').addEventListener('click', prevSlide);
  document.getElementById('fs-btn').addEventListener('click', () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
    } else {
      document.exitFullscreen().catch(() => {});
    }
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
      e.preventDefault();
      nextSlide();
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      prevSlide();
    } else if (e.key === 'Home') {
      e.preventDefault();
      goToSlide(0);
    } else if (e.key === 'End') {
      e.preventDefault();
      goToSlide(totalSlides - 1);
    } else if (e.key === 'f' || e.key === 'F') {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch(() => {});
      } else {
        document.exitFullscreen().catch(() => {});
      }
    }
  });

  function resizeStage() {
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const scale = Math.min(vw / 1920, vh / 1080);
    stage.style.transform = 'scale(' + scale + ')';
  }
  window.addEventListener('resize', resizeStage);
  resizeStage();

  let idleTimer;
  const controls = document.getElementById('deck-controls');
  function resetIdle() {
    controls.classList.remove('controls-hidden');
    clearTimeout(idleTimer);
    idleTimer = setTimeout(() => {
      controls.classList.add('controls-hidden');
    }, 4000);
  }
  window.addEventListener('mousemove', resetIdle);
  resetIdle();
</script>

</body>
</html>
"""

def generate_slide_01():
    return """
    <!-- SLIDE 01 (TEORI 1) -->
    <div class="slide-canvas active" id="slide-01">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 1 · LANDASAN TEORETIS PENGANGGARAN MODAL DINAMIS</span>
          <span class="header-context">Manajemen Keuangan · Evaluasi Penganggaran Modal dalam Ketidakpastian</span>
        </div>
        <h1 class="action-title">Integrasi Ekonometrika Stokastik Membuktikan Probabilitas Keberhasilan Finansial 73,8% Berdasarkan Model Ketidakpastian Pindyck</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT GAMBAR 1 · SIMULASI STOKASTIK BAB II</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">16.384 Lintasan Quasi-Monte Carlo</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 12px;">Kurva S-Curve Distribusi Kumulatif Kelayakan Finansial Proyek</h2>

            <!-- Inline SVG S-Curve & Comparison -->
            <div style="flex: 1; display: flex; align-items: center; justify-content: center;">
              <svg viewBox="0 0 760 380" style="width: 100%; height: 350px;">
                <!-- Grid lines -->
                <line x1="80" y1="50" x2="720" y2="50" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="80" y1="120" x2="720" y2="120" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="80" y1="190" x2="720" y2="190" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="80" y1="260" x2="720" y2="260" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="80" y1="330" x2="720" y2="330" stroke="#94a3b8" stroke-width="2"/>
                <line x1="80" y1="40" x2="80" y2="330" stroke="#94a3b8" stroke-width="2"/>
                <line x1="380" y1="40" x2="380" y2="330" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4"/>

                <!-- Axis Labels -->
                <text x="380" y="360" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#0e1c4f" text-anchor="middle">Ambang Batas NPV = USD 0,00</text>
                <text x="180" y="360" font-family="'JetBrains Mono', monospace" font-size="11" fill="#a82323" text-anchor="middle">-USD 100M</text>
                <text x="580" y="360" font-family="'JetBrains Mono', monospace" font-size="11" fill="#0d8253" text-anchor="middle">+USD 100M</text>
                
                <text x="65" y="335" font-family="'JetBrains Mono', monospace" font-size="11" fill="#64748b" text-anchor="end">0%</text>
                <text x="65" y="195" font-family="'JetBrains Mono', monospace" font-size="11" fill="#64748b" text-anchor="end">50%</text>
                <text x="65" y="55" font-family="'JetBrains Mono', monospace" font-size="11" fill="#64748b" text-anchor="end">100%</text>

                <!-- Curve 1: Unlevered Stand-Alone (Red) P(NPV>0)=4.8% -->
                <path d="M 80 325 C 180 320, 260 280, 320 180 C 350 110, 370 70, 420 55 L 720 50" fill="none" stroke="#a82323" stroke-width="3" stroke-dasharray="6 3"/>
                <circle cx="380" cy="95" r="5" fill="#a82323"/>
                <text x="390" y="95" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#a82323">P(NPV &gt; 0) = 4,8% (Asumsi Statis)</text>

                <!-- Curve 2: Structured Project Finance (Emerald) P(NPV>0)=73.8% -->
                <path d="M 80 330 C 220 328, 300 310, 360 250 C 420 170, 480 80, 600 52 L 720 50" fill="none" stroke="#0d8253" stroke-width="4"/>
                <circle cx="380" cy="225" r="6" fill="#0d8253"/>
                <text x="395" y="225" font-family="'Space Grotesk', sans-serif" font-size="12" font-weight="700" fill="#0d8253">P(NPV &gt; 0) = 73,8% (Struktur Project Finance)</text>

                <!-- VaR Callout -->
                <rect x="90" y="140" width="165" height="50" rx="4" fill="#fbebee" stroke="#f87171" stroke-width="1"/>
                <text x="100" y="160" font-family="'Space Grotesk', sans-serif" font-size="10.5" font-weight="700" fill="#991b1b">VaR 95% = -USD 71,00M</text>
                <text x="100" y="178" font-family="'Plus Jakarta Sans', sans-serif" font-size="10" fill="#7f1d1d">CVaR 95% = -USD 87,27M</text>
              </svg>
            </div>

            <!-- Bottom Strip: Thermodynamic CF Comparison -->
            <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 10px 14px; margin-top: 10px;">
              <div style="display: flex; justify-content: space-between; align-items: center; font-size: 11.5px; font-weight: 700; margin-bottom: 6px;">
                <span style="color: var(--text-primary); text-transform: uppercase;">Rekonsiliasi Batas Fisik Termodinamika Output 1.050 GWh</span>
                <span style="font-family: 'JetBrains Mono', monospace; color: var(--accent-cyan);">Hukum I dan II Termodinamika</span>
              </div>
              <div style="display: flex; gap: 8px;">
                <div style="flex: 1; padding: 6px 10px; background: #ffffff; border-radius: 4px; border-left: 3px solid var(--accent-crimson); font-size: 11.5px;">
                  <div style="color: var(--text-muted); font-size: 10px;">Asumsi Statis 60 MW</div>
                  <strong style="color: var(--accent-crimson); font-family: 'JetBrains Mono', monospace;">CF 199,77% (Anomali Fisika)</strong>
                </div>
                <div style="flex: 1; padding: 6px 10px; background: #ffffff; border-radius: 4px; border-left: 3px solid #64748b; font-size: 11.5px;">
                  <div style="color: var(--text-muted); font-size: 10px;">Batas Maksimal Teoretis</div>
                  <strong style="color: #334155; font-family: 'JetBrains Mono', monospace;">CF 100,00% (Batas Fisika)</strong>
                </div>
                <div style="flex: 1.2; padding: 6px 10px; background: #ffffff; border-radius: 4px; border-left: 3px solid var(--accent-emerald); font-size: 11.5px;">
                  <div style="color: var(--text-muted); font-size: 10px;">Masterplan Efektif 130 MW</div>
                  <strong style="color: var(--accent-emerald); font-family: 'JetBrains Mono', monospace;">CF 92,20% (Ideal Baseload)</strong>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">INFERENSI EKONOMETRIKA STOKASTIK</span>
            <h2 class="card-title">Kerangka Ketidakpastian Pindyck (1991)</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">73,8%</span>
              <span class="stat-label">Probabilitas Kelayakan Finansial P(NPV &gt; 0)</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Scrambled Sobol QMC (N = 16.384)</span>
                <span class="kv-val">69,4x Lebih Presisi dari PRNG</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Student-t Copula (df = 4)</span>
                <span class="kv-val">VaR 95% Terlindungi -USD 71,00M</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Bayesian MCMC Enthalpy Decline</span>
                <span class="kv-val text-emerald">Laju Deplesi 1,075% (BF10 18,45)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Uji Stres Standalone 60 MW Murni</span>
                <span class="kv-val text-emerald">NPV +USD 42,18M · IRR 12,85%</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Model linier deterministik mengabaikan ketidakpastian geologis. Melalui simulasi stokastik Sobol berdiskrepansi rendah, peluang kelayakan proyek melonjak dari 4,8% menjadi 73,8% saat didukung struktur utang lunak 4,50%, memvalidasi kelayakan proyek di bawah ketidakpastian.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 01 / 10</span>
      </div>
    </div>
    """

def generate_slide_02():
    return """
    <!-- SLIDE 02 (TEORI 2) -->
    <div class="slide-canvas" id="slide-02">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 1 · LANDASAN TEORETIS VALUASI OPSI RIIL</span>
          <span class="header-context">Manajemen Keuangan · Teori Opsi Riil & Pengambilan Keputusan Bertahap</span>
        </div>
        <h1 class="action-title">Fleksibilitas Manajerial Opsi Ekspansi Tahap 2 Bernilai USD 194,22 Juta Mentransformasi Kelayakan Proyek Menjadi Expanded NPV Positif</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT GAMBAR 2 · REAL OPTIONS VALUATION BRIDGE</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Framework Dixit & Pindyck (1994)</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 12px;">Jembatan Nilai Strategis dari Defisit Statis Menuju Expanded NPV</h2>

            <!-- Inline SVG Waterfall Valuation Bridge -->
            <div style="flex: 1; display: flex; align-items: center; justify-content: center;">
              <svg viewBox="0 0 760 360" style="width: 100%; height: 330px;">
                <!-- Baseline zero -->
                <line x1="60" y1="240" x2="720" y2="240" stroke="#94a3b8" stroke-width="2"/>
                <text x="50" y="244" font-family="'JetBrains Mono', monospace" font-size="11" fill="#64748b" text-anchor="end">USD 0</text>

                <!-- Bar 1: Base Case Statis (-105.11M) -->
                <rect x="90" y="240" width="90" height="70" fill="#a82323" rx="4"/>
                <text x="135" y="280" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">-105,11</text>
                <text x="135" y="330" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#a82323" text-anchor="middle">Base Statis</text>

                <!-- Connector 1 -->
                <line x1="180" y1="310" x2="220" y2="310" stroke="#cbd5e1" stroke-dasharray="3"/>

                <!-- Bar 2: Opsi Ekspansi BSM (+192.79M) -->
                <rect x="220" y="110" width="90" height="200" fill="#0070ba" rx="4"/>
                <text x="265" y="210" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">+192,79</text>
                <text x="265" y="330" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#0070ba" text-anchor="middle">Opsi BSM</text>

                <!-- Connector 2 -->
                <line x1="310" y1="110" x2="350" y2="110" stroke="#cbd5e1" stroke-dasharray="3"/>

                <!-- Bar 3: Efisiensi Greenium (+22.40M) -->
                <rect x="350" y="86" width="90" height="24" fill="#0d8253" rx="4"/>
                <text x="395" y="103" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">+22,40</text>
                <text x="395" y="330" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#0d8253" text-anchor="middle">Greenium</text>

                <!-- Connector 3 -->
                <line x1="440" y1="86" x2="480" y2="86" stroke="#cbd5e1" stroke-dasharray="3"/>

                <!-- Bar 4: Kredit Karbon (+58.70M) -->
                <rect x="480" y="30" width="90" height="56" fill="#c5832b" rx="4"/>
                <text x="525" y="62" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">+58,70</text>
                <text x="525" y="330" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#c5832b" text-anchor="middle">Karbon SPE</text>

                <!-- Connector 4 -->
                <line x1="570" y1="30" x2="610" y2="30" stroke="#cbd5e1" stroke-dasharray="3"/>

                <!-- Bar 5: Final Strategic Expanded NPV (+168.80M) -->
                <rect x="610" y="65" width="105" height="175" fill="#0e1c4f" stroke="#34d399" stroke-width="2.5" rx="5"/>
                <text x="662" y="150" font-family="'JetBrains Mono', monospace" font-size="14" font-weight="700" fill="#34d399" text-anchor="middle">+168,80M</text>
                <text x="662" y="330" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#0e1c4f" text-anchor="middle">Expanded NPV</text>
              </svg>
            </div>

            <!-- Bottom Summary Strip: BSM Parameter -->
            <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 9px 14px; margin-top: 8px;">
              <div style="display: flex; justify-content: space-between; font-size: 12px; font-family: 'JetBrains Mono', monospace; font-weight: 600; color: var(--text-primary);">
                <span>Underlying S0 USD 450,00M</span>
                <span>Strike X USD 380,00M</span>
                <span>Volatilitas σ 25,00%</span>
                <span>Tenor T 5,00 Thn</span>
                <span>Risk-Free r 6,25% (UST+200bps)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card card-navy" style="flex: 1;">
            <span class="card-kicker">VALUASI OPSI AMERIKA DINAMIS</span>
            <h2 class="card-title">Model LSMC Longstaff & Schwartz (2001)</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">USD 194,22M</span>
              <span class="stat-label">Nilai Fleksibilitas Opsi Amerika (LSMC)</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Opsi Beli Eropa (Formula BSM)</span>
                <span class="kv-val text-cyan">USD 192,79 Juta</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Premi Eksekusi Dini (Early Exercise)</span>
                <span class="kv-val text-emerald">+USD 1,43 Juta</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Opsi Penundaan / Abandonment Gate 1</span>
                <span class="kv-val">USD 54,76 Juta</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Sensitivitas Suku Bunga Bebas Risiko</span>
                <span class="kv-val">r 4,25% → USD 172,70M</span>
              </div>
            </div>

            <div class="callout-box" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Penilaian DCF statis mengabaikan hak manajerial untuk menyesuaikan kapasitas. Menggunakan model Black-Scholes dan regresi polinomial ortogonal Laguerre LSMC, hak ekspansi Tahap 2 bernilai USD 194,22 Juta, membalikkan kerugian statis menjadi Strategic Expanded NPV surplus USD 168,80 Juta (BSM) hingga USD 170,23 Juta (LSMC).
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 02 / 10</span>
      </div>
    </div>
    """

def generate_slide_03():
    return """
    <!-- SLIDE 03 (TEORI 3) -->
    <div class="slide-canvas" id="slide-03">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 1 · LANDASAN TEORETIS STRUKTUR MODAL & WACC</span>
          <span class="header-context">Manajemen Keuangan · Struktur Modal Optimal & Pembiayaan Proyek Hijau</span>
        </div>
        <h1 class="action-title">Rekonstruksi WACC 7,10% Ditopang Utang Hijau Lunak 4,50% Serta Empat Pilar Regulasi Energi Nasional</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT MATRIKS TEORI · STRUKTUR MODAL & REGULASI NASIONAL</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Berk & DeMarzo (2020) · Ross et al. (2022)</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 12px;">Mekanisme Rekonstruksi WACC Non-Recourse SPV dan Landasan Hukum</h2>

            <!-- WACC Decomposition Box -->
            <div style="background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 14px 18px; margin-bottom: 12px;">
              <div style="font-family: 'Space Grotesk', sans-serif; font-size: 12px; font-weight: 700; color: var(--text-primary); text-transform: uppercase; margin-bottom: 6px;">
                Formula Rekonstruksi WACC Pembiayaan Proyek Non-Recourse
              </div>
              <div style="font-family: 'JetBrains Mono', monospace; font-size: 14px; font-weight: 700; color: var(--accent-navy); margin-bottom: 6px;">
                WACC = (0,40 × 11,00%) + (0,60 × 4,50% × (1 - 0)) = 4,40% + 2,70% = 7,10%
              </div>
              <p style="font-size: 12px; line-height: 1.45; color: var(--text-muted);">
                Saat Tax Holiday PPh Badan 0% berlaku (t = 0), pelindung pajak utang (tax shield) bernilai nihil. Efisiensi WACC dari 10,20% ke 7,10% murni ditopang oleh porsi pinjaman sindikasi hijau berbunga lunak 4,50% (JETP/ETM multilateral).
              </p>
            </div>

            <!-- Matriks 4 Pilar Regulasi -->
            <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-bottom: 10px;">
              <div style="padding: 10px 12px; background: #ffffff; border-radius: 6px; border: 1px solid #cbd5e1; border-left: 3px solid var(--accent-cyan);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--accent-cyan);">1. UU No. 21 Tahun 2014</div>
                <div style="font-size: 11.5px; line-height: 1.4; color: var(--text-prose); margin-top: 3px;">
                  Mendeklasifikasi panas bumi dari sektor pertambangan, mengizinkan eksplorasi di kawasan hutan konservasi dengan kepastian hukum izin pemanfaatan 30 tahun.
                </div>
              </div>
              <div style="padding: 10px 12px; background: #ffffff; border-radius: 6px; border: 1px solid #cbd5e1; border-left: 3px solid var(--accent-emerald);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--accent-emerald);">2. PMK 130/2020 jo. PMK 69/2024</div>
                <div style="font-size: 11.5px; line-height: 1.4; color: var(--text-prose); margin-top: 3px;">
                  Pembebasan PPh Badan 100% untuk industri pionir EBT (Tier 10 tahun capex mandiri Rp 5T s.d. 15T; Tier 20 tahun skenario klaster regional EBT &gt; Rp 30T).
                </div>
              </div>
              <div style="padding: 10px 12px; background: #ffffff; border-radius: 6px; border: 1px solid #cbd5e1; border-left: 3px solid var(--accent-amber);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--accent-amber);">3. Perpres No. 112 Tahun 2022</div>
                <div style="font-size: 11.5px; line-height: 1.4; color: var(--text-prose); margin-top: 3px;">
                  Penetapan tarif batas atas (ceiling tariff) pembangkit geotermal USD 0,094/kWh berdenominasi valas serta jaminan penjaminan kelayakan finansial PT PII.
                </div>
              </div>
              <div style="padding: 10px 12px; background: #ffffff; border-radius: 6px; border: 1px solid #cbd5e1; border-left: 3px solid var(--card-hero-navy);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--card-hero-navy);">4. PSAK 216 / 223 / 236 & POJK 14</div>
                <div style="font-size: 11.5px; line-height: 1.4; color: var(--text-prose); margin-top: 3px;">
                  Standardisasi larangan depresiasi aset CIP, kapitalisasi bunga masa konstruksi (IDC), metodologi uji impairment FVLCD vs VIU, dan legalitas kredit karbon SPE-GRK.
                </div>
              </div>
            </div>

            <!-- Strategic Insight Box -->
            <div style="padding: 8px 12px; background: #f8fafc; border-radius: 6px; border: 1px dashed #cbd5e1; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">Sinergi Struktur Finansial & Regulasi</strong> — Kombinasi pinjaman sindikasi hijau multilateral (JETP/ETM kupon 4,50%) dengan fasilitas Tax Holiday 20 tahun memangkas WACC riil ke 7,10%, mempertahankan bantalan kenaikan suku bunga hingga 235 bps di atas titik impas kelayakan proyek.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">STRUKTUR MODAL OPTIMAL</span>
            <h2 class="card-title">Parameter CAPM & Persamaan Hamada</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">βL 1,164</span>
              <span class="stat-label">Re-levered Beta Ekuitas Proyek (dari βU 0,465)</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Unlevered Beta Industri (Damodaran)</span>
                <span class="kv-val">βU = 0,465</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Persamaan Hamada βL = βU[1+(1-t)(D/E)]</span>
                <span class="kv-val text-emerald">βL = 1,164 (D/E = 1,50)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Biaya Ekuitas Ke = Rf + βL(ERP)</span>
                <span class="kv-val">Ke = 11,00% (Rf 4,25% + ERP 5,80%)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Bauran Utang Lunak Sindikasi Hijau</span>
                <span class="kv-val">60,00% (Kupon Bunga Kd 4,50%)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Full-Cycle Break-Even WACC</span>
                <span class="kv-val text-amber">9,45% (Bantalan +235 bps)</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Melalui penyesuaian beta terregulasi dan pembiayaan non-recourse berbunga lunak 4,50%, WACC proyek turun signifikan ke 7,10%. Tanpa bergantung pada tax shield yang nihil di masa Tax Holiday, proyek tetap membukukan toleransi kenaikan suku bunga hingga batas impas 9,45%.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 03 / 10</span>
      </div>
    </div>
    """

def generate_slide_04():
    return """
    <!-- SLIDE 04 (TEORI 4) -->
    <div class="slide-canvas" id="slide-04">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 1 · LANDASAN TEORETIS MIKROSTRUKTUR PASAR & DIVIDEN</span>
          <span class="header-context">Manajemen Keuangan · Mikrostruktur Pasar Modal & Kebijakan Dividen</span>
        </div>
        <h1 class="action-title">Kelangkaan Free Float 3,01% Menjelaskan Disparitas Multiples Pasar Sementara Kebijakan Dividen Residual Menjaga Likuiditas</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT DERIVASI TEORITIS · AMIHUD ILLIQUIDITY & FINITE GGM</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Amihud (2002) · Bhattacharya (1979) · Gordon (1959)</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 12px;">Dinamika Pasar Terkunci dan Derivasi Model Anuitas Dividen Terhingga</h2>

            <!-- Visual Bar: Share Ownership Structure -->
            <div style="margin-bottom: 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11.5px; font-weight: 700; color: var(--text-muted); margin-bottom: 4px;">
                <span>Sponsor Terkunci (96,99% — 129,76 Miliar Lembar)</span>
                <span style="color: var(--accent-cyan);">Free Float Publik (3,01% — 4,03 Miliar Lembar)</span>
              </div>
              <div style="width: 100%; height: 16px; background: #e2e8f0; border-radius: 8px; overflow: hidden; display: flex;">
                <div style="width: 96.99%; height: 100%; background: var(--card-hero-navy);"></div>
                <div style="width: 3.01%; height: 100%; background: var(--accent-cyan);"></div>
              </div>
            </div>

            <!-- Formula Box 1: Amihud -->
            <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 10px 14px; margin-bottom: 10px;">
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <strong style="font-size: 12px; color: var(--text-primary); text-transform: uppercase;">1. Rasio Ketidaklikuiditas Amihud (Amihud Illiquidity Ratio)</strong>
                <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--accent-cyan);">Amihud (2002)</span>
              </div>
              <div style="font-family: 'JetBrains Mono', monospace; font-size: 12.5px; font-weight: 700; color: var(--accent-navy); margin-bottom: 4px;">
                ILLIQ_t = |R_t| / (P_t × Volume_t) → Transaksi Rp 50M–100M memicu dampak harga 5%–10%
              </div>
              <p style="font-size: 11.5px; color: var(--text-muted);">
                Tingginya kelipatan valuasi P/E 360x dan EV/EBITDA 110,5x mencerminkan cornered market di mana permintaan institusional ESG membentur pasokan publik yang sangat tipis.
              </p>
            </div>

            <!-- Formula Box 2: Finite GGM Derivation -->
            <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 10px 14px; margin-bottom: 10px;">
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <strong style="font-size: 12px; color: var(--text-primary); text-transform: uppercase;">2. Penurunan Rumus Model Dividen Terhingga 30 Tahun (Finite GGM)</strong>
                <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--accent-emerald);">Ross et al. (2022)</span>
              </div>
              <div style="font-family: 'JetBrains Mono', monospace; font-size: 12.5px; font-weight: 700; color: var(--accent-emerald); margin-bottom: 4px;">
                P0 = Σ [ Dt / (1+Ke)^t ] + [ TV30 / (1+Ke)^30 ] = USD 87,42M + USD 21,03M = USD 108,45M
              </div>
              <p style="font-size: 11.5px; color: var(--text-muted);">
                Nilai kapitalisasi ekuitas terhingga USD 108,45 Juta berselisih hanya 8,9% dari model abadi Gordon (USD 119,17 Juta), membuktikan keandalan model dividen di masa konsesi terbatas.
              </p>
            </div>

            <!-- Strategic Reconciliation Box -->
            <div style="background: #ffffff; border: 1px dashed #cbd5e1; border-radius: 6px; padding: 8px 12px; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">3. Rekonsiliasi Valuasi & Kebijakan Dividen Residual</strong> — Teori pensinyalan Bhattacharya (1979) menegaskan menahan dividen selama fase konstruksi 2026–2030 bukan sinyal kelemahan, melainkan kebijakan kehati-hatian (managed residual dividend) untuk membiayai capex ekuitas USD 288M dan menjaga kovenan DSCR sindikasi bank.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">KEBIJAKAN DIVIDEN RESIDUAL</span>
            <h2 class="card-title">Teori Pensinyalan & Solvabilitas Konstruksi</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">8,9%</span>
              <span class="stat-label">Deviasi Model Anuitas 30 Tahun vs Gordon Abadi</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Model Gordon Growth Abadi (GGM)</span>
                <span class="kv-val">P2030 = USD 119,17M (PV 78,50M)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Model Anuitas Dividen 30 Tahun</span>
                <span class="kv-val text-emerald">USD 108,45 Juta (Tervalidasi)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Teori Pensinyalan (Bhattacharya 1979)</span>
                <span class="kv-val">Menahan Dividen = Menjaga Solvabilitas</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Managed Residual Policy</span>
                <span class="kv-val text-cyan">Alokasi Utama EPC dan DSRA 6 Bulan</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Memaksakan dividen saat konstruksi memicu risiko gagal bayar kredit perbankan. Berdasarkan teori pensinyalan Bhattacharya (1979), menahan dividen selama fase konstruksi melindungi solvabilitas proyek dan memvalidasi kapitalisasi ekuitas terhingga sebesar USD 108,45 Juta.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 04 / 10</span>
      </div>
    </div>
    """

def generate_slide_05():
    return """
    <!-- SLIDE 05 (KASUS 1 - SOAL 1) -->
    <div class="slide-canvas" id="slide-05">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 2 · STUDI KASUS SOAL 1 · STRATEGI INVESTASI & DE-RISKING</span>
          <span class="header-context">Studi Kasus BREN Hamiding · Evaluasi Efektivitas Belanja Modal & Portofolio EBT</span>
        </div>
        <h1 class="action-title">Infrastruktur Bersama USD 180 Juta Memangkas Blended Capex Menjadi USD 8,46M/MW Ditopang Daya Dukung Kas Bebas BREN</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT TABEL 3.1 & 3.3 · KINERJA AUDITAN BREN & ALOKASI CAPEX</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Laporan Keuangan Konsolidasian WTP</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 10px;">Profil Keuangan Auditan FY 2023–2025 dan Dekomposisi Belanja Modal</h2>

            <!-- Table Audited BREN -->
            <table class="data-table" style="margin-bottom: 12px;">
              <thead>
                <tr>
                  <th>Indikator Keuangan Kunci</th>
                  <th>FY 2023 Auditan</th>
                  <th>FY 2024 Auditan</th>
                  <th>FY 2025 Auditan</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>Pendapatan Konsolidasian</td>
                  <td class="cell-mono">USD 594,9M</td>
                  <td class="cell-mono">USD 596,8M</td>
                  <td class="cell-mono">USD 605,0M (+1,4%)</td>
                </tr>
                <tr>
                  <td>EBITDA Konsolidasian (Margin)</td>
                  <td class="cell-mono">USD 501,9M (84,4%)</td>
                  <td class="cell-mono">USD 514,9M (86,3%)</td>
                  <td class="cell-mono text-emerald">USD 518,0M (85,62%)</td>
                </tr>
                <tr>
                  <td>Rasio Utang Bank / Ekuitas (DER)</td>
                  <td class="cell-mono">4,20x</td>
                  <td class="cell-mono">2,75x</td>
                  <td class="cell-mono">2,36x (Silabus Kasus)</td>
                </tr>
                <tr>
                  <td>Rasio Cakupan Utang (DSCR Induk)</td>
                  <td class="cell-mono">2,24x</td>
                  <td class="cell-mono">2,15x</td>
                  <td class="cell-mono text-emerald">2,20x (Sangat Kuat)</td>
                </tr>
              </tbody>
            </table>

            <!-- Capex Shared Platform Strip -->
            <div style="background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px; padding: 10px 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11.5px; font-weight: 700; text-transform: uppercase; color: var(--text-primary); margin-bottom: 6px;">
                <span>Alokasi Fasilitas Bersama Masterplan 130 MW (Lampiran 1)</span>
                <span style="color: var(--accent-emerald);">Penghematan Belanja Modal 55%</span>
              </div>
              <div style="display: flex; gap: 8px;">
                <div style="flex: 1; padding: 6px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1;">
                  <div style="font-size: 10.5px; color: var(--text-muted);">Tahap 1 Khusus 60 MW</div>
                  <strong style="font-family: 'JetBrains Mono', monospace; font-size: 13px; color: var(--text-primary);">USD 12,00M/MW</strong>
                </div>
                <div style="flex: 1; padding: 6px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1;">
                  <div style="font-size: 10.5px; color: var(--text-muted);">Tahap 2 Marjinal (+70 MW)</div>
                  <strong style="font-family: 'JetBrains Mono', monospace; font-size: 13px; color: var(--accent-emerald);">USD 5,43M/MW</strong>
                </div>
                <div style="flex: 1.2; padding: 6px 8px; background: rgba(0, 112, 186, 0.08); border-radius: 4px; border: 1px solid rgba(0, 112, 186, 0.25);">
                  <div style="font-size: 10.5px; color: var(--accent-cyan); font-weight: 700;">Blended Penuh 130 MW</div>
                  <strong style="font-family: 'JetBrains Mono', monospace; font-size: 13px; color: var(--accent-cyan);">USD 8,46M/MW</strong>
                </div>
              </div>
            </div>

            <!-- Strategic Insight Box -->
            <div style="margin-top: 10px; padding: 8px 12px; background: #ffffff; border-radius: 6px; border: 1px dashed #cbd5e1; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">Rasional Fasilitas Bersama USD 180 Juta</strong> — Seluruh belanja transmisi 150 kV 45 km, gardu induk, jalan akses, dan pembebasan lahan 1.500 Ha dibebankan penuh pada Tahap 1, sehingga Tahap 2 murni menikmati biaya marjinal ekspansi dan menghasilkan tingkat pengembalian investasi yang tinggi.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">KEPUTUSAN STRUKTUR PENDANAAN</span>
            <h2 class="card-title">Daya Dukung Arus Kas Bebas Induk</h2>

            <div class="stat-callout">
              <span class="stat-number text-cyan">USD 8,46M</span>
              <span class="stat-label">Blended Capex per MW Masterplan 130 MW</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Surplus Kas Bebas Induk (Tabel 3.3)</span>
                <span class="kv-val text-emerald">+USD 89,9M/th (USD 359,6M)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Porsi Ekuitas Hamiding 40%</span>
                <span class="kv-val">USD 288,00M (Didanai Mandiri)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Talangan Bunga Subordinasi IDC</span>
                <span class="kv-val">USD 52,49M (Kas Bebas Induk)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Beban Dilusi Saham (Skenario B)</span>
                <span class="kv-val text-emerald">0,00% (Tanpa Rights Issue)</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Capex Tahap 1 sebesar USD 720 Juta memuat infrastruktur bersama senilai USD 180 Juta yang memangkas biaya marjinal Tahap 2 ke USD 5,43M/MW. Dengan arus kas bebas induk USD 89,9 Juta per tahun, porsi ekuitas proyek dan IDC didanai mandiri 100% tanpa dilusi pemegang saham.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 05 / 10</span>
      </div>
    </div>
    """

def generate_slide_06():
    return """
    <!-- SLIDE 06 (KASUS 2 - SOAL 2) -->
    <div class="slide-canvas" id="slide-06">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 2 · STUDI KASUS SOAL 2 · STANDAR AKUNTANSI & PENILAIAN ASET</span>
          <span class="header-context">Studi Kasus BREN Hamiding · Kepatuhan Akuntansi Pelaporan & Uji Penurunan Nilai</span>
        </div>
        <h1 class="action-title">Kepatuhan PSAK 216 Mengeliminasi Depresiasi 2026 Serta Menghasilkan Headroom Penurunan Nilai +USD 68,03 Juta</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT UJI PENURUNAN NILAI · PSAK 236 / IAS 36</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Subbab 4.2.3 Paragraf 18</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 12px;">Komparasi Nilai Terpulihkan vs Nilai Tercatat Aset Konstruksi</h2>

            <!-- Impairment Bar Chart SVG -->
            <div style="flex: 1; display: flex; align-items: center; justify-content: center;">
              <svg viewBox="0 0 760 320" style="width: 100%; height: 300px;">
                <!-- Threshold Line: Carrying Amount 720M -->
                <rect x="80" y="12" width="285" height="24" fill="#fbebee" rx="4" stroke="#a82323" stroke-width="1"/>
                <text x="92" y="28" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="700" fill="#a82323">Garis Batas Carrying Amount USD 720,00M</text>
                <line x1="80" y1="180" x2="655" y2="180" stroke="#a82323" stroke-width="2" stroke-dasharray="6"/>
                <text x="662" y="184" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="700" fill="#a82323">720,00M</text>

                <!-- Bar 1: Carrying Amount (720M) -->
                <rect x="110" y="180" width="100" height="110" fill="#94a3b8" rx="4"/>
                <text x="160" y="240" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">720,00</text>
                <text x="160" y="310" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#334155" text-anchor="middle">Carrying Aset</text>

                <!-- Bar 2: FVLCD Pasar 2026 (788.03M) Headroom +68.03M -->
                <rect x="250" y="112" width="100" height="178" fill="#0070ba" rx="4"/>
                <text x="300" y="145" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">788,03</text>
                <text x="300" y="310" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#0070ba" text-anchor="middle">FVLCD (+68M)</text>

                <!-- Bar 3: VIU Operasional 2026 (688.82M) -->
                <rect x="390" y="212" width="100" height="78" fill="#64748b" rx="4"/>
                <text x="440" y="250" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">688,82</text>
                <text x="440" y="310" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#64748b" text-anchor="middle">VIU 2026</text>

                <!-- Bar 4: VIU saat COD 2030 (888.01M) Headroom +115.52M -->
                <rect x="530" y="32" width="100" height="258" fill="#0d8253" rx="4"/>
                <text x="580" y="65" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">888,01</text>
                <text x="580" y="310" font-family="'Space Grotesk', sans-serif" font-size="11" font-weight="700" fill="#0d8253" text-anchor="middle">VIU COD (+115M)</text>
              </svg>
            </div>

            <!-- Bottom Strip: Stress Test -->
            <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 9px 14px; margin-top: 6px;">
              <div style="display: flex; justify-content: space-between; font-size: 12px; color: var(--text-primary);">
                <span><strong>Uji Stres Deplesi Entalpi 2,5% per Tahun</strong></span>
                <span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--accent-emerald);">Nilai Terpulihkan USD 742,15M (Headroom Aman +USD 22,15M)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card card-navy" style="flex: 1;">
            <span class="card-kicker">KEPATUHAN STANDAR AKUNTANSI</span>
            <h2 class="card-title">Penegakan PSAK 216 & PSAK 223</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">USD 0,00</span>
              <span class="stat-label">Beban Depresiasi Sah Tahun 2026 (PSAK 216 Par. 55)</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Nilai Buku Bersih (NBV) Akhir 2026</span>
                <span class="kv-val">USD 720,00M Utuh (vs 691,2M)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Lahan Konsesi 1.500 Ha (Par. 58)</span>
                <span class="kv-val">USD 110,00M (Non-Depreciable)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Akumulasi Bunga Konstruksi (IDC)</span>
                <span class="kv-val text-cyan">USD 52,49M (Kapitalisasi ke Aset)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Carrying Amount saat COD 2030</span>
                <span class="kv-val">USD 772,49 Juta (Aset Lengkap)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Putusan Uji Penurunan Nilai</span>
                <span class="kv-val text-emerald">Rugi Impairment NIHIL (USD 0)</span>
              </div>
            </div>

            <div class="callout-box" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Asumsi statis membebankan depresiasi prematur USD 28,8 Juta saat aset masih dibangun. Berdasarkan PSAK 216, depresiasi 2026 adalah nol dan nilai buku tercatat utuh USD 720 Juta. Uji penurunan nilai membuktikan aset memiliki bantalan pasar USD 68,03 Juta, sehingga rugi penurunan nilai mutlak nihil.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 06 / 10</span>
      </div>
    </div>
    """

def generate_slide_07():
    return """
    <!-- SLIDE 07 (KASUS 3 - SOAL 3) -->
    <div class="slide-canvas" id="slide-07">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 2 · STUDI KASUS SOAL 3 · ARBITRASE WACC & MODEL DCF</span>
          <span class="header-context">Studi Kasus BREN Hamiding · Rekonstruksi Finansial Arus Kas Diskonto & Monetisasi Karbon</span>
        </div>
        <h1 class="action-title">Rekonstruksi DCF Membalikkan Defisit Silabus Menjadi Dynamic NPV +USD 87,89 Juta dan Equity IRR 14,39%</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT TABEL 4.3 & GAMBAR 4 · MATRIKS 4 SKENARIO DCF</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Rekonstruksi Finansial Terverifikasi</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 10px;">Perbandingan Empat Skenario Pemodelan Arus Kas Diskonto</h2>

            <!-- Matrix Table -->
            <table class="data-table" style="margin-bottom: 12px;">
              <thead>
                <tr>
                  <th>Model Evaluasi</th>
                  <th>WACC</th>
                  <th>Net Present Value</th>
                  <th>Tingkat IRR</th>
                  <th>Periode Pengembalian</th>
                </tr>
              </thead>
              <tbody>
                <tr style="background: rgba(168, 35, 35, 0.04);">
                  <td><strong>Model A (Asumsi Kasus Statis)</strong></td>
                  <td class="cell-mono">10,20%</td>
                  <td class="cell-mono text-crimson">-USD 105,11M</td>
                  <td class="cell-mono">8,29%</td>
                  <td class="cell-mono">10,64 Thn (Simple)</td>
                </tr>
                <tr>
                  <td><strong>Model B (Realistis COD 2030)</strong></td>
                  <td class="cell-mono">10,20%</td>
                  <td class="cell-mono text-crimson">-USD 178,13M</td>
                  <td class="cell-mono">7,00%</td>
                  <td class="cell-mono">12,85 Thn</td>
                </tr>
                <tr>
                  <td><strong>Model C (Levered Project Finance)</strong></td>
                  <td class="cell-mono text-cyan">7,10%</td>
                  <td class="cell-mono text-emerald">+USD 9,50M</td>
                  <td class="cell-mono">11,39%</td>
                  <td class="cell-mono text-emerald">8,33 / 8,88 Thn</td>
                </tr>
                <tr style="background: rgba(13, 130, 83, 0.06);">
                  <td><strong>Model D (Komprehensif Tim Penyaji)</strong></td>
                  <td class="cell-mono text-cyan">7,10%</td>
                  <td class="cell-mono text-emerald" style="font-weight: 700;">+USD 87,89M</td>
                  <td class="cell-mono text-emerald" style="font-weight: 700;">IRR 14,39% (Equity)</td>
                  <td class="cell-mono text-emerald" style="font-weight: 700;">7,20 Thn (Equity)</td>
                </tr>
              </tbody>
            </table>

            <!-- SVG Horizontal Tornado Strip -->
            <div style="background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px; padding: 10px 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--text-primary); margin-bottom: 6px;">
                <span>Sensitivitas Tornado 6 Parameter Kunci (Gambar 4 Makalah)</span>
                <span style="color: var(--accent-amber);">Titik Impas WACC 9,45%</span>
              </div>
              <div style="display: flex; flex-direction: column; gap: 5px;">
                <div style="display: flex; justify-content: space-between; font-size: 11px;">
                  <span>Tarif Listrik PPA (±15%)</span>
                  <span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--text-primary);">Dampak NPV ±USD 54,20M</span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 11px;">
                  <span>Faktor Kapasitas CF (85% s.d. 95%)</span>
                  <span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--text-primary);">Dampak NPV ±USD 38,10M</span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 11px;">
                  <span>Biaya Modal WACC (6,10% s.d. 9,45%)</span>
                  <span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--accent-emerald);">NPV Bertahan Positif s.d. 9,45%</span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 11px;">
                  <span>Kredit Karbon SPE-GRK (USD 4,40/ton)</span>
                  <span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--accent-cyan);">Injeksi Kas +USD 6,72M/th (Base NPV +USD 81,35M)</span>
                </div>
              </div>
            </div>

            <!-- Strategic Insight Box -->
            <div style="margin-top: 10px; padding: 8px 12px; background: #ffffff; border-radius: 6px; border: 1px dashed #cbd5e1; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">Resolusi Arbitrase Silabus</strong> — Model A dan B silabus membukukan defisit akibat WACC komersial 10,20% dan depresiasi prematur. Model D Tim Penyaji membuktikan kelayakan kokoh dengan WACC riil 7,10% dan Tax Holiday, memberikan bantalan suku bunga +235 bps hingga titik impas WACC 9,45%.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">KEPUTUSAN KELAYAKAN FINANSIAL</span>
            <h2 class="card-title">Model D Komprehensif</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">+USD 87,89M</span>
              <span class="stat-label">Dynamic NPV (WACC 7,10% · Equity IRR 14,39%)</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Tax Holiday 20 Thn (Skenario Klaster)</span>
                <span class="kv-val text-emerald">NPV +USD 87,89M</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Tax Holiday 10 Thn (Basis Mandiri)</span>
                <span class="kv-val text-emerald">NPV +USD 61,80M</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Kredit Karbon SPE-GRK IDXCarbon</span>
                <span class="kv-val">+USD 6,72M/th (Base +USD 81,35M)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Project IRR (Basis FCFF Tanpa Utang)</span>
                <span class="kv-val">12,85% (&gt; WACC 7,10%)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Full-Cycle Break-Even WACC</span>
                <span class="kv-val text-amber">9,45% (Bantalan +235 bps)</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Rekonstruksi DCF membuktikan proyek Hamiding sangat layak. Mengintegrasikan struktur utang hijau 60%, insentif Tax Holiday, dan kredit karbon, proyek menghasilkan Dynamic NPV surplus USD 87,89 Juta dan Equity IRR 14,39%, dengan bantalan aman WACC hingga 9,45%.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 07 / 10</span>
      </div>
    </div>
    """

def generate_slide_08():
    return """
    <!-- SLIDE 08 (KASUS 4 - SOAL 4) -->
    <div class="slide-canvas" id="slide-08">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 2 · STUDI KASUS SOAL 4 · DEKONSTRUKSI MULTIPLES PASAR</span>
          <span class="header-context">Studi Kasus BREN Hamiding · Pendekatan Pasar, Multiples Komparatif & MVA Ekuitas</span>
        </div>
        <h1 class="action-title">Distorsi Likuiditas Menjelaskan Valuasi Saham Sementara Hamiding Menginjeksi Nilai Intrinsik Bersih +Rp 14,70/Saham</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT TABEL 4.4 & GAMBAR 5 · BENCHMARK PEERS & SOTP FLOOR</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Kepatuhan Analisis Multiples Soal 4</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 10px;">Perbandingan Kelipatan Valuasi Emiten Panas Bumi Global</h2>

            <!-- Table Multiples with Star Energy -->
            <table class="data-table" style="margin-bottom: 12px;">
              <thead>
                <tr>
                  <th>Emiten Panas Bumi</th>
                  <th>P/E Ratio</th>
                  <th>EV/EBITDA</th>
                  <th>P/BV Multiple</th>
                  <th>Free Float</th>
                </tr>
              </thead>
              <tbody>
                <tr style="background: rgba(168, 35, 35, 0.04);">
                  <td><strong>BREN (Silabus / ATH)</strong></td>
                  <td class="cell-mono text-crimson">360,0x</td>
                  <td class="cell-mono text-crimson">44,0x</td>
                  <td class="cell-mono">53,9x</td>
                  <td class="cell-mono">3,01% (Squeeze)</td>
                </tr>
                <tr>
                  <td><strong>BREN (Normalisasi)</strong></td>
                  <td class="cell-mono">88,4x</td>
                  <td class="cell-mono">34,2x</td>
                  <td class="cell-mono">14,8x</td>
                  <td class="cell-mono">3,01%</td>
                </tr>
                <tr>
                  <td>PGEO (Pertamina Geothermal)</td>
                  <td class="cell-mono text-emerald">18,5x</td>
                  <td class="cell-mono text-emerald">9,8x</td>
                  <td class="cell-mono">1,7x</td>
                  <td class="cell-mono">10,05% (Likuid)</td>
                </tr>
                <tr>
                  <td>ACEN Corporation (Filipina)</td>
                  <td class="cell-mono">28,4x</td>
                  <td class="cell-mono">14,2x</td>
                  <td class="cell-mono">1,4x</td>
                  <td class="cell-mono">21,30%</td>
                </tr>
                <tr>
                  <td>Ormat Technologies (NYSE)</td>
                  <td class="cell-mono">43,2x</td>
                  <td class="cell-mono">16,4x</td>
                  <td class="cell-mono">2,2x</td>
                  <td class="cell-mono">98,50%</td>
                </tr>
                <tr style="background: rgba(13, 130, 83, 0.06);">
                  <td><strong>Star Energy (Transaksi Jawa)</strong></td>
                  <td class="cell-mono text-emerald">~18,0x</td>
                  <td class="cell-mono text-emerald">~8,8x</td>
                  <td class="cell-mono">~2,5x</td>
                  <td class="cell-mono text-emerald">USD 2,63M/MW</td>
                </tr>
              </tbody>
            </table>

            <!-- Bottom SOTP Price Strip -->
            <div style="background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px; padding: 10px 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--text-primary); margin-bottom: 6px;">
                <span>Koridor Valuasi SOTP Terminal TradingView (Gambar 5 Makalah)</span>
                <span style="color: var(--accent-cyan);">Titik POC Rp 2.158</span>
              </div>
              <div style="display: flex; gap: 8px;">
                <div style="flex: 1; padding: 6px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1;">
                  <div style="font-size: 10px; color: var(--text-muted);">Tier 1 Star Energy Jawa</div>
                  <strong style="font-family: 'JetBrains Mono', monospace; font-size: 12.5px;">Rp 515–750</strong>
                </div>
                <div style="flex: 1.2; padding: 6px 8px; background: rgba(13, 130, 83, 0.08); border-radius: 4px; border: 1px solid rgba(13, 130, 83, 0.3);">
                  <div style="font-size: 10px; color: var(--accent-emerald); font-weight: 700;">Tier 2 SOTP Fundamental</div>
                  <strong style="font-family: 'JetBrains Mono', monospace; font-size: 12.5px; color: var(--accent-emerald);">Rp 1.800–2.450</strong>
                </div>
                <div style="flex: 1; padding: 6px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1;">
                  <div style="font-size: 10px; color: var(--text-muted);">Harga ATH Spekulatif</div>
                  <strong style="font-family: 'JetBrains Mono', monospace; font-size: 12.5px; color: var(--accent-crimson);">Rp 12.100</strong>
                </div>
              </div>
            </div>

            <!-- Strategic Insight Box -->
            <div style="margin-top: 10px; padding: 8px 12px; background: #ffffff; border-radius: 6px; border: 1px dashed #cbd5e1; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">Dekonstruksi Disparitas Pasar</strong> — Kelipatan bursa ekstrem BREN (P/E 88x–360x) merupakan anomali struktural akibat kelangkaan pasokan saham publik (free float 3,01%), bukan cerminan nilai fundamental. Proyek Hamiding memberikan injeksi nilai ekuitas riil +USD 87,89 Juta (+Rp 14,70/lembar) yang memperkuat batas bawah fundamental SOTP.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">SINTESIS TIGA PERTANYAAN SOAL 4</span>
            <h2 class="card-title">Injeksi Nilai Fundamental</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">+Rp 14,70</span>
              <span class="stat-label">Injeksi Nilai Intrinsik per Lembar Saham</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Soal 4a (Overvalued vs Fundamental)</span>
                <span class="kv-val text-amber">Overvalued Float, Floor SOTP Kuat</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Soal 4b (Injeksi Nilai Intrinsik)</span>
                <span class="kv-val text-emerald">+Rp 10,84 s.d. +Rp 14,70/saham</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Market Value Added (MVA Ekuitas)</span>
                <span class="kv-val text-emerald">+81,38% (PV Ekuitas USD 522M)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Soal 4c (ESG Sentimen vs Riil)</span>
                <span class="kv-val">Manfaat Riil Bunga 4,50% & Karbon</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Kelipatan bursa BREN berakar dari kelangkaan saham publik 3,01%, bukan gelembung aset yang rapuh. Dibandingkan transaksi historis Star Energy 8,8x EV/EBITDA, proyek Hamiding memberikan fondasi fundamental riil dengan menyuntikkan nilai intrinsik bersih hingga Rp 14,70 per saham dan menciptakan MVA ekuitas 81,38%.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 08 / 10</span>
      </div>
    </div>
    """

def generate_slide_09():
    return """
    <!-- SLIDE 09 (KASUS 5 - SOAL 5) -->
    <div class="slide-canvas" id="slide-09">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 2 · STUDI KASUS SOAL 5 · KEBIJAKAN DIVIDEN & KOVENAN UTANG</span>
          <span class="header-context">Studi Kasus BREN Hamiding · Kebijakan Dividen Korporasi & Rekonsiliasi Model Gordon</span>
        </div>
        <h1 class="action-title">Kebijakan Dividen Residual Pasca-COD Melindungi Kovenan Utang dan Memvalidasi Kapitalisasi Ekuitas USD 119,17 Juta</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT GAMBAR 6 & LAMPIRAN 3 · JADWAL KAS & DSCR</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Kepatuhan Kovenan Sindikasi Bank</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 10px;">Komparasi Tuntutan Dividen Silabus vs Realisasi Terkelola Tim Penyaji</h2>

            <!-- Table Dividend Comparison -->
            <table class="data-table" style="margin-bottom: 12px;">
              <thead>
                <tr>
                  <th>Periode Waktu</th>
                  <th>Tuntutan Silabus Soal 5a</th>
                  <th>Realisasi Tim Penyaji</th>
                  <th>Rasio DSCR Proyek</th>
                </tr>
              </thead>
              <tbody>
                <tr style="background: rgba(168, 35, 35, 0.04);">
                  <td>Tahun 2028 (Puncak Capex USD 270M)</td>
                  <td class="cell-mono text-crimson">USD 6,81 Juta</td>
                  <td class="cell-mono text-emerald">USD 0,00 (Ditahan)</td>
                  <td class="cell-mono">Silabus 1,05x (Default)</td>
                </tr>
                <tr>
                  <td>Tahun 2029 (Konstruksi Akhir)</td>
                  <td class="cell-mono text-crimson">USD 7,15 Juta</td>
                  <td class="cell-mono text-emerald">USD 0,00 (Ditahan)</td>
                  <td class="cell-mono">Masa Konstruksi</td>
                </tr>
                <tr>
                  <td>Tahun 2030 (COD Q3 Komersial)</td>
                  <td class="cell-mono text-crimson">USD 7,51 Juta</td>
                  <td class="cell-mono text-cyan">USD 5,55M (Lock-Up DSRA)</td>
                  <td class="cell-mono">Grace Period Bank</td>
                </tr>
                <tr style="background: rgba(13, 130, 83, 0.06);">
                  <td>Tahun 2031 (Operasi Penuh Perdana)</td>
                  <td class="cell-mono text-crimson">USD 7,88 Juta</td>
                  <td class="cell-mono text-emerald" style="font-weight: 700;">USD 12,70M (Cair Penuh)</td>
                  <td class="cell-mono text-emerald" style="font-weight: 700;">1,40x (Lolos Kovenan)</td>
                </tr>
              </tbody>
            </table>

            <!-- Bottom DSCR Strip -->
            <div style="background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px; padding: 10px 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--text-primary); margin-bottom: 4px;">
                <span>Ketahanan Kovenan Utang Sindikasi (Ambang Batas Minimum ≥ 1,30x)</span>
                <span style="color: var(--accent-emerald);">Saldo Kas Akhir USD 65,00M</span>
              </div>
              <div style="display: flex; gap: 8px;">
                <div style="flex: 1; padding: 5px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1; font-size: 11.5px;">
                  <span style="color: var(--text-muted);">Proyek Thn 1 (2031)</span> — <strong style="font-family: 'JetBrains Mono', monospace; color: var(--accent-emerald);">1,40x</strong>
                </div>
                <div style="flex: 1; padding: 5px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1; font-size: 11.5px;">
                  <span style="color: var(--text-muted);">Proyek Stabil (2035)</span> — <strong style="font-family: 'JetBrains Mono', monospace; color: var(--accent-emerald);">1,65x</strong>
                </div>
                <div style="flex: 1.2; padding: 5px 8px; background: rgba(13, 130, 83, 0.08); border-radius: 4px; border: 1px solid rgba(13, 130, 83, 0.3); font-size: 11.5px;">
                  <span style="color: var(--accent-emerald); font-weight: 700;">Konsolidasi BREN</span> — <strong style="font-family: 'JetBrains Mono', monospace; color: var(--accent-emerald);">2,15x–2,20x</strong>
                </div>
              </div>
            </div>

            <!-- Strategic Insight Box -->
            <div style="margin-top: 10px; padding: 8px 12px; background: #ffffff; border-radius: 6px; border: 1px dashed #cbd5e1; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">Resolusi Solvabilitas Dividen</strong> — Tuntutan dividen silabus sebesar USD 29,35 Juta selama masa konstruksi memicu kegagalan bayar utang (default) karena menekan DSCR ke 1,05x. Kebijakan dividen residual Tim Penyaji menahan dividen hingga COD 2030, menjaga saldo cadangan utang DSRA, dan mencairkan akumulasi kas USD 12,70 Juta di 2031 dengan DSCR aman 1,40x s.d. 1,65x.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card" style="flex: 1;">
            <span class="card-kicker">SOLVABILITAS & GORDON MODEL</span>
            <h2 class="card-title">Mekanisme Dividen Pasca-COD</h2>

            <div class="stat-callout">
              <span class="stat-number text-emerald">USD 12,70M</span>
              <span class="stat-label">Total Kas Dividen Cair Pasca-COD 2030–2031</span>
            </div>

            <div class="kv-list">
              <div class="kv-row">
                <span class="kv-key">Tuntutan Dividen Silabus 2028–2031</span>
                <span class="kv-val text-crimson">USD 29,35M (Memicu Default)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Dividen Sah Masa Konstruksi</span>
                <span class="kv-val text-emerald">USD 0,00 (Managed Residual)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Dividen Perdana 2031 + Rilis DSRA</span>
                <span class="kv-val text-emerald">USD 12,70 Juta (Setelah Servis)</span>
              </div>
              <div class="kv-row">
                <span class="kv-key">Valuasi GGM Terminal COD 2030</span>
                <span class="kv-val">P2030 = USD 119,17M (PV 78,50M)</span>
              </div>
            </div>

            <div class="callout-box callout-emerald" style="margin-top: auto;">
              <strong>Rangkuman Eksekutif</strong> — Membayar dividen saat puncak konstruksi 2028 melanggar kovenan dan mengancam solvabilitas. Tim Penyaji menerapkan managed residual dividend policy — dividen ditahan selama konstruksi dan baru dicairkan pasca-COD tahun 2031 sebesar USD 12,70 Juta, mempertahankan DSCR di 1,65x dan memvalidasi GGM terhingga USD 108,45 Juta.
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 09 / 10</span>
      </div>
    </div>
    """

def generate_slide_10():
    return """
    <!-- SLIDE 10 (KASUS 6 - STRATEGIS) -->
    <div class="slide-canvas" id="slide-10">
      <div class="slide-header">
        <div class="header-top-rail">
          <span class="kicker-tag">BAGIAN 2 · SINTESIS STRATEGIS · ROADMAP EKSEKUSI & PUTUSAN AKHIR</span>
          <span class="header-context">Studi Kasus BREN Hamiding · Sintesis Rekomendasi Terapan & Putusan Eksekutif Akhir</span>
        </div>
        <h1 class="action-title">Roadmap 24 Triwulan Memandu Integrasi Bisnis Menuju Putusan Akhir Persetujuan Penuh Investasi BREN Hamiding</h1>
      </div>

      <div class="active-stage">
        <!-- Exhibit Col (62%) -->
        <div class="exhibit-col">
          <div class="bento-card" style="flex: 1; padding: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px;">
              <span class="card-kicker">EXHIBIT ROADMAP 24 TRIWULAN · AKSI STRATEGIS 2026–2031</span>
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; color: var(--accent-cyan);">Master Actionable Timeline</span>
            </div>
            <h2 class="card-title" style="font-size: 16px; margin-bottom: 12px;">Arsitektur Eksekusi 4 Fase Strategis Menuju Operasi Komersial</h2>

            <!-- 4-Phase Grid -->
            <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-bottom: 12px;">
              <!-- Phase 1 -->
              <div style="padding: 10px 12px; background: #f8fafc; border-radius: 6px; border: 1px solid #cbd5e1; border-top: 3px solid var(--accent-cyan);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--accent-cyan);">FASE I (2026) — Delineasi & Fiskal</div>
                <div style="font-size: 11.5px; line-height: 1.45; color: var(--text-prose); margin-top: 4px;">
                  Survei 3D MT, pemboran 3 sumur delineasi HMD-01..03, pengesahan Tax Holiday 20 th PMK 130/2020 jo. PMK 69/2024, dan pencatatan aset CIP utuh USD 720M.
                </div>
              </div>
              <!-- Phase 2 -->
              <div style="padding: 10px 12px; background: #f8fafc; border-radius: 6px; border: 1px solid #cbd5e1; border-top: 3px solid var(--accent-emerald);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--accent-emerald);">FASE II (2027) — FID & Sindikasi</div>
                <div style="font-size: 11.5px; line-height: 1.45; color: var(--text-prose); margin-top: 4px;">
                  Persetujuan FID Gate 2 dewan komisaris, amandemen PPA Take-or-Pay 30 th, dan financial close pinjaman hijau sindikasi USD 432M kupon bunga 4,50%.
                </div>
              </div>
              <!-- Phase 3 -->
              <div style="padding: 10px 12px; background: #f8fafc; border-radius: 6px; border: 1px solid #cbd5e1; border-top: 3px solid var(--accent-amber);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--accent-amber);">FASE III (2028–2030) — EPC & COD</div>
                <div style="font-size: 11.5px; line-height: 1.45; color: var(--text-prose); margin-top: 4px;">
                  Konstruksi pondasi turbin 60 MW dan transmisi 150 kV 45 km, uji keandalan 72 jam, dan Commercial Operation Date resmi Q3 2030 (aliran kas perdana PLN).
                </div>
              </div>
              <!-- Phase 4 -->
              <div style="padding: 10px 12px; background: #f8fafc; border-radius: 6px; border: 1px solid #cbd5e1; border-top: 3px solid var(--card-hero-navy);">
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 11.5px; font-weight: 700; color: var(--card-hero-navy);">FASE IV (2031) — Monetisasi & Opsi</div>
                <div style="font-size: 11.5px; line-height: 1.45; color: var(--text-prose); margin-top: 4px;">
                  Monetisasi karbon SPE-GRK (+USD 6,7M/th), Green-Tariff smelter IWIP Halmahera (penangkal EU CBAM), dividen cair USD 12,70M, dan eksekusi opsi 130 MW.
                </div>
              </div>
            </div>

            <!-- Bottom Decarbonization Strip -->
            <div style="background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px; padding: 10px 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--text-primary); margin-bottom: 4px;">
                <span>Dampak Hilirisasi Nikel Halmahera & Transisi Energi Nasional</span>
                <span style="color: var(--accent-emerald);">Net Zero Emission 2060</span>
              </div>
              <div style="display: flex; gap: 8px;">
                <div style="flex: 1; padding: 5px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1; font-size: 11px;">
                  Reduksi Emisi — <strong style="font-family: 'JetBrains Mono', monospace; color: var(--accent-emerald);">840k Ton CO2e/th</strong>
                </div>
                <div style="flex: 1; padding: 5px 8px; background: #ffffff; border-radius: 4px; border: 1px solid #cbd5e1; font-size: 11px;">
                  Penghematan Solar — <strong style="font-family: 'JetBrains Mono', monospace;">142M Liter/th</strong>
                </div>
                <div style="flex: 1.2; padding: 5px 8px; background: rgba(13, 130, 83, 0.08); border-radius: 4px; border: 1px solid rgba(13, 130, 83, 0.3); font-size: 11px;">
                  Kepatuhan Ekspor — <strong style="color: var(--accent-emerald);">Penangkal Regulasi EU CBAM</strong>
                </div>
              </div>
            </div>

            <!-- Strategic Integration Box -->
            <div style="margin-top: 10px; padding: 8px 12px; background: #ffffff; border-radius: 6px; border: 1px dashed #cbd5e1; font-size: 11.5px; color: var(--text-prose); line-height: 1.45;">
              <strong style="color: var(--text-primary);">Sintesis Nilai Tambah Industri</strong> — PLTP Hamiding bukan sekadar proyek ketenagalistrikan independen, melainkan jangkar transisi energi hijau bagi kawasan industri hilirisasi nikel Halmahera (IWIP). Penyediaan listrik EBT memangkas emisi 840k ton CO2e/th, menjamin premi ekspor nikel bebas bea karbon Eropa, dan memaksimalkan nilai ekuitas pemegang saham BREN.
            </div>
          </div>
        </div>

        <!-- Panel Col (38%) -->
        <div class="panel-col">
          <div class="bento-card card-navy" style="flex: 1; border: 2px solid var(--accent-amber);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
              <span class="card-kicker" style="color: #fbbf24;">PUTUSAN INVESTASI EKSEKUTIF</span>
              <span class="pill-badge pill-amber" style="background: rgba(251, 191, 36, 0.2); color: #fbbf24; border-color: rgba(251, 191, 36, 0.4);">UNANIMOUS GO</span>
            </div>
            
            <h2 class="card-title" style="color: #ffffff; font-size: 20px; margin-bottom: 10px;">PROYEK DISETUJUI SECARA PENUH</h2>

            <div style="display: flex; flex-direction: column; gap: 6px; font-size: 12px; margin-bottom: 10px;">
              <div style="display: flex; justify-content: space-between; padding: 5px 8px; background: rgba(255,255,255,0.06); border-radius: 4px;">
                <span>1. Finansial Teruji</span>
                <strong style="color: #34d399; font-family: 'JetBrains Mono', monospace;">Dynamic NPV +USD 87,89M (IRR 14%)</strong>
              </div>
              <div style="display: flex; justify-content: space-between; padding: 5px 8px; background: rgba(255,255,255,0.06); border-radius: 4px;">
                <span>2. Akuntansi Patuh</span>
                <strong style="color: #38bdf8; font-family: 'JetBrains Mono', monospace;">Depresiasi CIP $0 · Headroom +$68M</strong>
              </div>
              <div style="display: flex; justify-content: space-between; padding: 5px 8px; background: rgba(255,255,255,0.06); border-radius: 4px;">
                <span>3. Opsi Riil Bernilai</span>
                <strong style="color: #fbbf24; font-family: 'JetBrains Mono', monospace;">Fleksibilitas Opsi USD 194,22M</strong>
              </div>
              <div style="display: flex; justify-content: space-between; padding: 4px 8px; background: rgba(255,255,255,0.06); border-radius: 4px;">
                <span>4. Nilai Intrinsik Riil</span>
                <strong style="color: #34d399; font-family: 'JetBrains Mono', monospace;">Suntikan Fundamental +Rp 14,70/Lembar</strong>
              </div>
              <div style="display: flex; justify-content: space-between; padding: 4px 8px; background: rgba(255,255,255,0.06); border-radius: 4px;">
                <span>5. Solvabilitas Terkunci</span>
                <strong style="color: #e2e8f0; font-family: 'JetBrains Mono', monospace;">DSCR 1,65x & Ekuitas Kas Mandiri</strong>
              </div>
            </div>

            <div class="callout-box" style="margin-top: auto; font-size: 11.5px; padding: 8px 10px;">
              <strong>Rangkuman Eksekutif</strong> — Proyek PLTP Hamiding 60 MW terbukti sangat layak dan memenuhi seluruh pilar kelayakan investasi profesional. Didukung kontrak PPA 30 tahun, insentif fiskal, dan dekarbonisasi industri Halmahera, Tim Penyaji merekomendasikan keputusan paripurna — Proyek disetujui penuh (Unanimous GO).
            </div>
          </div>
        </div>
      </div>

      <div class="slide-footer">
        <span class="deck-identifier">PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING</span>
        <span class="slide-counter">SLIDE 10 / 10</span>
      </div>
    </div>
    """

def verify_zero_colon_and_integrity(html_content):
    cleaned = re.sub(r'<script.*?</script>', '', html_content, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r'<style.*?</style>', '', cleaned, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r'<!--.*?-->', '', cleaned, flags=re.DOTALL)
    
    # Strip HTML tags
    text_content = re.sub(r'<[^>]+>', ' ', cleaned)
    lines = text_content.split('\n')
    colon_violations = []
    for line_idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            continue
        if ':' in stripped:
            if not 'http' in stripped and not 'url(' in stripped:
                colon_violations.append((line_idx + 1, stripped))
    
    if colon_violations:
        print(f"FAILED: Found {len(colon_violations)} colon violations in visible slide text!")
        for idx, text in colon_violations[:10]:
            print(f"  Line {idx}: {text}")
        raise ValueError("Zero-colon violation detected!")
    else:
        print("SUCCESS: Exactly 0 colons found in visible text. Strict Zero-Colon mandate fully upheld!")

def main():
    print("Generating Master HTML5 Presentation Stage (1920x1080)...")
    slides_code = "\n".join([
        generate_slide_01(),
        generate_slide_02(),
        generate_slide_03(),
        generate_slide_04(),
        generate_slide_05(),
        generate_slide_06(),
        generate_slide_07(),
        generate_slide_08(),
        generate_slide_09(),
        generate_slide_10(),
    ])

    final_html = HTML_TEMPLATE.replace("{SLIDES_HTML}", slides_code)
    
    verify_zero_colon_and_integrity(final_html)

    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(final_html)

    print(f"Master HTML Deck generated: {OUTPUT_HTML}")
    print(f"File size: {os.path.getsize(OUTPUT_HTML):,} bytes")

if __name__ == '__main__':
    main()
