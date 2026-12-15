---
name: master-presentation
version: 1.1.0
description: >-
  Synthesizes best practices from Reveal.js, Slidev, Impress.js, Presenton,
  Slide-Wright, and PPTAgent to create high-craft, anti-slop presentations.
  Use when the user asks to create, design, or convert documents into an
  interactive HTML web presentation or an editable PowerPoint (.pptx) deck.
---

# Master Presentation Skill

Create high-impact, visually diverse, and interactive presentations by combining:
- **Outline-First Workflow** (`presentation-ai` / `presenton`)
- **Bespoke Theme & Single-File Interactive HTML** (`slide-wright` / `reveal.js` / `slidev`)
- **Spatial Transitions & Live Embedded Widgets** (`impress.js` / `slidev`)
- **Structured `.pptx` & Visual Verification Loops** (`PPTAgent` / `yuyuanweb/ai-ppt-generator`)

---

## Step 1: Clarify Format & Scope (Outline-First)

1. **Determine Output Format**:
   - **Interactive Web Deck (`.html`)** — Default when the user asks for an *interactive* presentation, web slides, live timers, clickable diagrams, or browser viewing.
   - **Editable PowerPoint (`.pptx`)** — When the user explicitly asks for `.pptx`, PowerPoint, or offline slide editing.
   - **Cinematic Image-Native Deck & Million-Dollar Poster (Nano Banana / `image-generator`)** — When the user asks for movie-grade lighting, editorial/IMAX poster slides, or rendering titles and SEO-rich text directly inside the artwork, then optionally packaging into `.html` + `.pptx`.
   - **Dual Output** — Offer both when appropriate.

2. **Analyze Source & Build an Outline**:
   - Read the source material thoroughly; never invent facts or metrics not present in the source.
   - Plan a slide-by-slide outline specifying for each slide:
     - **Slide Title & Core Takeaway** (1 sentence)
     - **Layout Pattern** (must vary across consecutive slides — never repeat the exact same layout 3 times in a row)
     - **Interactive Widget** (for HTML decks: e.g., breathing timer, clickable quadrant, flip cards, quiz, progress tracker)
   - If the request is ambiguous or large (>12 slides), present the outline to the user for quick confirmation before generating.

---

## Step 2: Bespoke Theme & Anti-Slop Design Rules

1. **Anti-Card-itis (No "Admin Dashboard" Look)**:
   - **Avoid boxing every group of text** in white rounded rectangles with gray borders and thick `border-top` stripes. That makes slides look like web dashboards, not presentations.
   - Use **borderless whitespace (≥ 35% open breathing room)**, **asymmetric split-bleed layouts** (e.g., 40% rich color panel / 60% clean canvas), and **typographic hierarchy** (oversized display numbers, tight tracking on headlines, generous line-height on body) to create structure without boxes.
   - When grouping items, prefer subtle tonal fills (`rgba(...)` without hard borders), hairline dividers, or floating glass/soft-shadow surfaces used sparingly.

2. **Topic-Matched Editorial Palette & Visual Anchors**:
   - Use curated, low-saturation harmonious palettes with subtle ambient gradients/mesh glows rather than harsh flat primary colors.
   - Every slide needs **one clear visual anchor**: an oversized typographic focal point, a custom inline SVG diagram (e.g., layered brain SVG, wave curve SVG), a split-bleed visual panel, or a clean interactive widget.

3. **Strict Information Density**:
   - **One idea per slide**. Target 30–60 words per slide; never paste raw paragraphs.
   - Split dense topics across 2 slides rather than shrinking font sizes below readable thresholds (`>= 14pt` in `.pptx`, `>= 1rem` in HTML).

4. **Layout Variety**:
   Alternate between:
   - Full-bleed Hero / Editorial Cover
   - Asymmetric Split-Screen (40/60 color-block vs. canvas)
   - Borderless Typographic Pillars with oversized index numbers
   - Custom SVG Diagram + Focused Insight
   - Interactive Practice / Widget Stage (cleanly integrated, not boxed-in)
   - Minimalist Closing Manifesto

---

## Step 3: Build the Presentation

### Option A: Interactive HTML Deck (`.html`)
Read [interactive-html-blueprint.md](./references/interactive-html-blueprint.md) before writing the HTML file.
- Produce a **single self-contained `.html` file** (zero external build step required; works offline via `file://` or local server).
- Must include:
  - Keyboard navigation (`ArrowRight`/`Space`, `ArrowLeft`, `O` for Overview Grid, `S` for Speaker Notes, `F` for Fullscreen).
  - Top/bottom progress bar & slide counter.
  - At least **2–3 domain-relevant interactive components** (e.g., interactive timer, clickable cards/tabs, self-check quiz, live quadrant explorer).

### Option B: Editable PowerPoint (`.pptx`)
Read [pptx-quality-checklist.md](./references/pptx-quality-checklist.md) before writing the Python script.
- Generate via `python-pptx` in a scratch script and save the `.pptx` to the workspace.
- Use 16:9 widescreen (`13.333 × 7.5 in`), consistent header/footer bars, and native PowerPoint shapes so every element remains editable.

### Option C: Cinematic Image-Native Deck & Million-Dollar Poster (Nano Banana / `image-generator`)
Read [cinematic-image-blueprint.md](./references/cinematic-image-blueprint.md) before invoking `image-generator`.
- Use `image-generator` subagents to render 16:9 widescreen slides or keynote posters with **IMAX-grade dual-tone rim lighting**, **3D metallic hero typography**, **no flat speaker lineups (use layered cinematic depth while 100% preserving real faces)**, **no dashboard boxes**, and **SEO-driven high-CTR Traditional Chinese/target-language hooks + titles rendered directly inside the artwork**.
- Inspect every generated image via `read_file` to ensure crisp, typo-free text and genuine million-dollar visual impact before delivery.
- For multi-slide decks, generate in small parallel batches (3–4 at a time) to avoid `429` rate limits, copy the saved `.jpg` files into a workspace `slides_nano/` folder, and package them into both an interactive 16:9 HTML viewer (`O` overview, `S` speaker notes, `F` fullscreen) and a full-bleed `.pptx`.

---

## Step 4: Verify Before Finishing

1. **Structural Check**:
   - For `.html`: Verify no unclosed tags, responsive scaling (`16:9` aspect container or viewport-fit), and all JS event listeners/widgets work without console errors.
   - For `.pptx`: Run a quick `python-pptx` verification command to confirm exact slide count and file integrity.
2. **Content Fidelity Check**:
   - Cross-check all numbers, names, and terms against the user's source file.
3. **Deliver**:
   - Provide a clickable link to the generated file(s) and list the keyboard shortcuts (for HTML) or slide structure summary.

---

## Step 5: Deterministic Verification Gate

Run `python scripts/verify_deck.py <file.pptx|file.html>` before delivering. It checks slide count, 16:9 size, minimum font size (pptx) and required navigation/shortcut hooks (html). Exit code 1 means fix before delivery.
