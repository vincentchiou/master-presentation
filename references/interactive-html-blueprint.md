# Interactive HTML Presentation Blueprint

Inspired by **Reveal.js**, **Slidev**, **Impress.js**, and **Slide-Wright**.

## 1. Core Architecture (Single-File Self-Contained)
- Pure HTML + CSS Variables + Vanilla ES6 JavaScript (zero build step, works offline).
- Fixed 16:9 stage scaled cleanly to any viewport, or full-viewport responsive flex/grid cards with smooth CSS transitions (`transform`, `opacity`).

## 2. Essential Navigation & Presenter Features
Implement these keyboard shortcuts and UI controls:
- `ArrowRight` / `ArrowDown` / `Space` / `PageDown`: Next slide (or next fragment step).
- `ArrowLeft` / `ArrowUp` / `PageUp`: Previous slide.
- `O` or `Escape`: Toggle **Overview Grid** (thumbnail grid of all slides; click any slide to jump).
- `S`: Toggle **Speaker Notes** drawer at the bottom of the screen.
- `F`: Toggle Fullscreen (`document.documentElement.requestFullscreen()`).
- Bottom HUD: Prev/Next buttons, `current / total` counter, and top progress bar (`width: (idx + 1) / total * 100%`).

## 3. High-Value Interactive Widgets (Pick 2–3 per Deck)
Instead of static text, turn key concepts into hands-on widgets:
- **Interactive Tabs / Stepper**: For multi-step methods (e.g., 4 breathing techniques, 0-1-2-3 steps).
- **Live Guided Timer / Animation**: CSS/JS countdown or pulsing breathing circle (e.g., 4-4-4-4 box breathing pacer, 90-second emotion wave timer).
- **Clickable 2×2 Matrix / Quadrant**: Clicking a quadrant highlights it and reveals tailored vocabulary or examples.
- **Flip Cards / Reveal-on-Click**: For Q&A, misconceptions vs. facts, or "Before ➔ After" reframing.
- **Self-Check / Mini Poll**: Interactive checklist or 1-click mood check-in that updates live on screen.

## 4. Visual & Accessibility Guardrails
- Minimum contrast ratio >= 4.5:1 for body text.
- Prevent scrolling overflow inside slides; keep content comfortably padded (`padding: 3rem 4rem`).
- Respect `prefers-reduced-motion` if heavy animations are used.
