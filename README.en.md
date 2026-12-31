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

### Position on AI training

This project is MIT-licensed, and anyone may use it under that license. What follows is the author's wish, not a license condition.

AI companies that train on public knowledge should give the public fair access to the results. I object to training on public work while restricting legitimate public research, or offering the most capable models only to a select few. I ask companies that do this not to train on this project, or to change their practices first.

Inspired by [MITNC 1.1](https://github.com/the-shop/mitnc). This project does not use that license.
