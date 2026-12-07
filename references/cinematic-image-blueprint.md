# Cinematic Image-Native Deck Blueprint (Nano Banana / `image-generator`)

Use this workflow when the user requests **movie-grade lighting**, **NotebookLM-style editorial poster slides**, or **text and titles rendered directly inside the artwork**.

## 1. Prompt Engineering Rules for Each Slide
Every `image-generator` prompt must specify:
1. **Aspect Ratio & Framing**: `16:9 widescreen cinematic presentation slide`.
2. **Lighting & Mood**: Volumetric light rays, golden-hour or dramatic chiaroscuro rim lighting, shallow depth of field, curated low-saturation film color grading (e.g., deep forest teal, warm terracotta, amber gold, warm paper tones).
3. **Anti-Card-itis**: Explicitly instruct `NO white boxes, NO dashboard cards, NO hard borders`.
4. **Asymmetric Negative Space**: Place the primary visual anchor on one side (40–50%) and reserve clean, softly blurred/dark negative space on the opposite side for typography.
5. **Concise On-Image Text**: Keep text tight (1 eyebrow, 1 main title, 2–4 short bullet points) so CJK/English characters render crisply.

## 2. Batching & Packaging Workflow
1. **Invoke `image-generator` in batches of 3–4** to avoid `429 Too Many Requests` quota spikes; retry any throttled slides after a brief pause.
2. **Collect & Copy**: `image-generator` saves `.jpg` files to the conversation's artifact directory. Copy them into `<workspace>/slides_nano/slide_01.jpg` .. `slide_0N.jpg`.
3. **Package Dual Outputs**:
   - **Interactive HTML Viewer**: Full-bleed 16:9 stage with smooth cross-fades, `←`/`→`/`Space` navigation, `O` Overview Grid, `S` Speaker Notes drawer, and `F` Fullscreen.
   - **Full-Bleed `.pptx`**: Use `python-pptx` (`13.333 × 7.5 in`) to embed each `slide_XX.jpg` at `(0, 0, prs.slide_width, prs.slide_height)`.
4. **Honest Text Inspection**: If any rendered slide has a minor character artifact, disclose it clearly or run a targeted edit.
