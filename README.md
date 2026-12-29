# video-transcript-cli

以 `python -m yt_dlp` 下載影片音訊，搭配 `faster-whisper` 在本機（自動偵測 NVIDIA CUDA / CPU）轉寫帶時間碼 UTF-8 逐字稿的 CLI 工具。自 [`SanHsien/ai-inbox`](https://github.com/SanHsien/ai-inbox) 獨立抽出，完整環境建置、已知陷阱與兩階段校對 SOP 見 [`docs/video-transcript-howto.md`](docs/video-transcript-howto.md)。

## 特色

- **Windows CUDA DLL 自動掛載**：自動將 pip 安裝的 `site-packages/nvidia/*/bin` 加入 `os.add_dll_directory` 與 `PATH`。
- **PyAV >= 17 相容保護**：保留 `av>=14,<17` 下限宣告給其他呼叫端，並於本工具執行期自動處理 `metadata_errors` 參數相容。
- **輸入與寫入安全**：只接受 `http(s)` 網址且經 `--` 傳入 `yt-dlp`；拒絕空白／控制字元；先寫暫存檔成功後原子取代 `transcript.txt`；記錄 `audio_source_url.txt` 避免跨網址誤用快取音訊。
- **Threads SSR 影片解析**：嚴格比對目標貼文 `post ID`，不誤抓推薦或引用影片。
- **Windows `cp950` 友善**：`argparse` 之前重設 UTF-8 輸出。

## 安裝與使用

```powershell
python -m pip install -r requirements.txt
# 需 NVIDIA GPU CUDA 加速時另外安裝：
python -m pip install -r requirements-cuda.txt

python tools/video_transcript.py "https://youtu.be/<id>" --out (Join-Path $env:TEMP 'vt-out') --lang zh --model small --device auto
```

## 測試

```powershell
python -m unittest discover -s tests -v
```

## 授權

MIT License — 見 [`LICENSE`](LICENSE) 與 [`NOTICE.md`](NOTICE.md)。
