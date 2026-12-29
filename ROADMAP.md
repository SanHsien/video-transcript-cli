# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-29` 自 [`SanHsien/ai-inbox`](https://github.com/SanHsien/ai-inbox) 獨立建立：含 `tools/video_transcript.py`、`requirements.txt`、`requirements-cuda.txt`、單元測試與每月 `dependency-freshness` workflow。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 重新確認 `av>=14,<17` 固定版本與執行期 patch 是否可移除 | `faster-whisper` 發布高於 `1.2.1` 的版本 | 在乾淨 venv 不經 patch 直接呼叫 `faster_whisper.audio.decode_audio()` 通過，再移除 `av<17` pin 與 `_patch_faster_whisper_av_open()` | 維護者 | `requirements.txt`；`docs/video-transcript-howto.md` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 讀取瀏覽器 Cookie 或繞過付費牆／私人影片登入 | 安全與使用條款邊界 | 不重新考慮 |
| 自動將下載音訊或逐字稿提交進 repo | 第三方內容版權與 repo 體積邊界 | 不重新考慮 |

## 維護方式

自有 repo，直推 `main`。改動後跑 `python -m unittest discover -s tests -v`；調整依賴宣告後跑 `python tools/check_dependency_freshness.py`。
