# voice-xtts

XTTS-v2 zero-shot voice cloning for the Jarvis dataset — the path to an
actual voice (the `voice-tts` baseline stays robotic by design).

Requires **Python 3.11** and FFmpeg; uv fetches Python automatically. The
pipeline uses the maintained `coqui-tts` fork (still imported as `TTS`).

```bash
make -C packages/pipelines/data/voice download export   # once
make prepare      # 48kHz wavs -> 22.05kHz mono + coqui metadata.csv
make reference    # pick reference.wav + transcript
make synth TEXT="At your service, sir." OUT=outputs/sir.wav
make finetune     # optional: coqui finetune (CPU-slow; prefer CI)
make doctor
```

Prepared data lands in `packages/pipelines/data/voice/datasets/jarvis-xtts/`
(gitignored with the rest of `datasets/`). Zero-shot synthesis needs only
the base model (~2 GB, downloaded by coqui on first use) + `reference.wav`.
