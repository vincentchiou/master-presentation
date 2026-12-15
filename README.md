# 🎞️ master-presentation

> 融合 Reveal.js、Slidev、Impress.js、Presenton、Slide-Wright、PPTAgent 最佳實務的**高質感、反套版（Anti-Slop）簡報生成技能**。可輸出互動 HTML 簡報、可編輯 PowerPoint (`.pptx`)，或電影級整圖簡報。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## ✨ 核心特色

- 📝 **Outline-First**：先確認格式與逐頁大綱（標題、一句話重點、版型、互動元件），超過 12 頁先請使用者確認。
- 🎨 **Anti-Slop 設計**：拒絕「後台儀表板卡片風」，留白 ≥ 35%、不對稱分割版面、每頁一個視覺錨點、每頁一個重點（30–60 字）。
- 🌐 **互動 HTML**：單檔離線可用，支援 `←/→/Space` 翻頁、`O` 總覽、`S` 講者備忘、`F` 全螢幕，含進度條與 2–3 個互動元件。
- 📊 **可編輯 PPTX**：16:9（13.333 × 7.5 in）、微軟正黑體、內文 ≥ 14pt、原生形狀。
- 🎬 **千萬級電影整圖簡報與海報**：使用 `image-generator` 產生 IMAX 級雙色輪廓光影與 3D 金屬立體字體，支援多人講者層次感群像與高點擊率 SEO 爆款文案圖文一體渲染，並可打包成 HTML 檢視器與滿版 PPTX。
- 🛡️ **確定性驗證閘門**：`scripts/verify_deck.py` 檢查頁數、16:9、字級、導覽快捷鍵。

## 📦 安裝方式

### Antigravity
```bash
git clone https://github.com/vincentchiou/master-presentation.git C:\Users\%USERNAME%\.gemini\config\skills\master-presentation
```

### Claude Code
```bash
git clone https://github.com/vincentchiou/master-presentation.git ~/.claude/skills/master-presentation
```

## 🛠️ 環境需求

- Python 3.10+ 與 `python-pptx`（輸出／驗證 `.pptx` 時）
- 無需建置工具（HTML 為單檔 Vanilla JS）

## 🚀 使用方式

```text
/master-presentation 把這份研習講義轉成 12 頁互動 HTML 簡報，含計時器與翻卡互動。
```

驗證輸出：

```bash
python scripts/verify_deck.py my_deck.pptx
python scripts/verify_deck.py my_deck.html
```

## 📁 專案結構

```text
master-presentation/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── LICENSE
├── scripts/verify_deck.py
├── references/
│   ├── interactive-html-blueprint.md
│   ├── pptx-quality-checklist.md
│   └── cinematic-image-blueprint.md
└── master-presentation_使用說明書.docx
```

## 📄 授權

MIT License © 2026 Vincent Chiou (邱文盛)
