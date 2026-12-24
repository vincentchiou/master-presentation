# Changelog / 更新日誌

## [v1.1.1] - 2026-12-24
- **考卷補漏（`verify_deck.py`）**：將 PPTX 字體下限檢查從 `10pt` 提升至 `14pt`，與規格書完全對齊。

所有關於 `master-presentation` 的重要變更皆記錄於此。

---

## [v1.1.0] - 2026-12-15

### Changed & Added
- 升級 **Option C（電影級整圖簡報與研習海報）** 至「千萬級 IMAX 大片規範」：
  - 嚴禁平淡大頭排排站，改採前後景深與 C 位主角層次感群像構圖，100% 保留講者真實五官並統一質感服裝與雙色輪廓光（Dual-tone Rim Light）。
  - 強制於海報／主視覺中無框線圖文一體渲染 **3D 鎏金立體主標** 與 **高點擊率 SEO 爆款文案**（頂部吸睛鉤子、痛點副標、時間標籤與講題）。
  - 強制要求以 `read_file` 實測檢視每張生成圖片的字體筆畫與視覺張力。

---

## [v1.0.0] - 2026-12-07

### Added
- 初版整理發佈：`SKILL.md` 與三份參考藍圖（互動 HTML、PPTX 品質檢核、電影級整圖簡報）。
- `scripts/verify_deck.py`：確定性驗證閘門（頁數、16:9、字級、導覽快捷鍵）。
- `README.md`、`LICENSE`（MIT）、`.gitignore`、`master-presentation_使用說明書.docx`。
- SKILL.md 新增 `version` 欄位與 Step 5 驗證步驟。
