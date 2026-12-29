# video-transcript-cli

A local CLI tool (`tools/video_transcript.py`) that downloads audio via `python -m yt_dlp` and transcribes timestamped UTF-8 transcripts with `faster-whisper` (auto-selecting NVIDIA CUDA `float16` or CPU `int8`).

Spun out from [`SanHsien/ai-inbox`](https://github.com/SanHsien/ai-inbox). See [`README.md`](README.md) and [`docs/video-transcript-howto.md`](docs/video-transcript-howto.md) for the full Traditional Chinese setup guide, benchmarks, and troubleshooting notes.

## Install & Usage

```powershell
python -m pip install -r requirements.txt
python -m pip install -r requirements-cuda.txt  # Optional NVIDIA CUDA wheels

python tools/video_transcript.py "https://youtu.be/<id>" --out (Join-Path $env:TEMP 'vt-out') --device auto
```

## Tests

```powershell
python -m unittest discover -s tests -v
```

## License

MIT License — see [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md).
