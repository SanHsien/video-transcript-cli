# AGENTS.md

本 repo 是本機影片下載與 CUDA/CPU Whisper 逐字稿轉寫 CLI（`tools/video_transcript.py`）。專案指令檔只放本檔，不建 `CLAUDE.md`、`GEMINI.md`。

## 鐵律

1. **單元測試零網路與零模型依賴**：CI 不安裝 `yt-dlp`／`faster-whisper`；所有核心防護（URL 驗證、`--` 選項注入防護、Threads 目標貼文解析、暫存檔原子寫入、PyAV `metadata_errors` 相容 patch）必須由純 stdlib unittest 鎖定。
2. **禁止提交第三方媒體或逐字稿**：音訊（`audio.*`）、`transcript.txt`、`audio_source_url.txt` 一律寫入 repo 外的暫存資料夾。
3. **不繞過付費牆／私人內容限制**：不讀取瀏覽器 Cookie、不繞過登入驗證。
4. **依賴下限不隨意拉高消音**：維持宣告需加 `# freshness-hold: <理由>`，暫緩升級寫 `.github/dependency-deferrals.json`。
5. **只推 `SanHsien/video-transcript-cli`**；GitHub Actions 一律釘住 commit SHA。

## 開發與驗證

- 單元測試（不設 `PYTHONUTF8`）：`python -m unittest discover -s tests -v`
- 依賴新鮮度檢查：`python tools/check_dependency_freshness.py --output (Join-Path $env:TEMP 'vt-freshness.md')`
- 使用說明與已知陷阱見 [`docs/video-transcript-howto.md`](docs/video-transcript-howto.md)。
