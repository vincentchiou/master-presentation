# Cinematic Image-Native Deck & Million-Dollar Poster Blueprint (Nano Banana / `image-generator`)

Use this workflow when the user requests **movie-grade lighting**, **IMAX keynote poster visuals**, or **text, titles, and SEO-driven hooks rendered directly inside the artwork**.

## 1. Prompt Engineering Rules for Each Slide & Keynote Poster
Every `image-generator` prompt must specify:
1. **Aspect Ratio & Framing**: `16:9 widescreen cinematic presentation slide` or `IMAX movie-poster keynote hero visual`.
2. **Million-Dollar Lighting & Mood**: Dramatic chiaroscuro, volumetric light rays, and **dual-tone rim lighting** (e.g., cyber electric blue + warm amber gold) over deep obsidian/midnight-navy backgrounds with subtle 3D holographic geometry, data particles, or neural light filaments.
3. **Anti-Card-itis**: Explicitly instruct `NO white boxes, NO dashboard cards, NO hard borders`.
4. **No Flat Lineups (Dynamic Layered Portraits)**: When featuring multiple speakers from reference photos, **never arrange them as a flat, boring passport-style row**. Use cinematic depth-of-field with a foreground center-hero stance and staggered side layers, 100% preserving real facial features while unifying wardrobe (e.g., sleek dark blazers) and studio lighting.
5. **SEO-Driven Viral Copy & 3D Typography (圖文一體渲染)**: Never settle for plain meeting titles on posters. Render high-CTR, SEO-rich copy directly into the negative space with crisp, zero-typo CJK/English typography:
   - **Eyebrow Hook**: Urgent/high-impact top hook (e.g., `2026 教育界核彈級重磅聯手｜顛覆課堂的終極實戰`).
   - **3D Metallic Hero Title**: Sculpted 3D gold/metallic glowing main title.
   - **SEO Pain-Point Subhead**: Keyword-rich, high-contrast hook addressing audience pain points (e.g., `拒絕單打獨鬥！AI多重人格 × 3D資源定制 × 教學神隊友全公開`).
   - **Action/Time Tag + Speaker Topics**: Clear schedule badge and speaker titles/topics cleanly anchored below each portrait without boxes.
6. **Mandatory Visual Inspection**: Always inspect every rendered `.jpg` via `read_file` to verify zero character artifacts and true cinematic impact before delivery.

## 2. Batching & Packaging Workflow
1. **Invoke `image-generator` in batches of 3–4** to avoid `429 Too Many Requests` quota spikes; retry any throttled slides after a brief pause.
2. **Collect & Copy**: `image-generator` saves `.jpg` files to the conversation's artifact directory. Copy them into the target workspace folder (or `<workspace>/slides_nano/slide_01.jpg` .. `slide_0N.jpg`).
3. **Package Dual Outputs (for multi-slide decks)**:
   - **Interactive HTML Viewer**: Full-bleed 16:9 stage with smooth cross-fades, `←`/`→`/`Space` navigation, `O` Overview Grid, `S` Speaker Notes drawer, and `F` Fullscreen.
   - **Full-Bleed `.pptx`**: Use `python-pptx` (`13.333 × 7.5 in`) to embed each `slide_XX.jpg` at `(0, 0, prs.slide_width, prs.slide_height)`.
