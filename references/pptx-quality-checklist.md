# Editable PowerPoint (`.pptx`) Quality Checklist

Inspired by **PPTAgent**, **siril9/presentation-skill**, and **yuyuanweb/ai-ppt-generator**.

## 1. Canvas & Typography Standards
- **Slide Size**: 16:9 Widescreen (`Inches(13.333)` × `Inches(7.5)`).
- **Font Family**: `"Microsoft JhengHei"` for Traditional Chinese; `"Calibri"` or `"Segoe UI"` for English.
- **Font Sizes**:
  - Cover Title: `40–48 pt`
  - Slide Title: `24–28 pt`
  - Card Heading: `16–20 pt`
  - Body / Bullets: `14–16 pt` (never below `13 pt`)
  - Footer / Page Number: `10–11 pt`

## 2. Anti-Overflow & Spacing Rules
- Always enable `tf.word_wrap = True` on every text frame.
- Leave at least `0.6–0.7 in` horizontal margins and `0.4–0.5 in` bottom clearance for the footer.
- Never place more than 4–5 bullets inside a single card; if content exceeds card height, split across two slides.
- Use native shapes (`ROUNDED_RECTANGLE`, accent bars, badges) rather than rasterizing text into images so the user can edit every word in PowerPoint.

## 3. Post-Generation Verification
Always run a verification command after generating the `.pptx`:
```python
from pptx import Presentation
prs = Presentation("output.pptx")
assert len(prs.slides) > 0
print("Verified slides:", len(prs.slides))
```
