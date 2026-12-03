![Akira.ai Banner](./assets/banner.jpg)

# Akira.ai

A fun AI VTuber and helper with a custom Live2D avatar.

## What is this?

Akira.ai is a voice-interactive AI companion featuring your custom **Design Genius White** Live2D avatar. It supports real-time voice conversations with lip-sync animation, and runs on your computer.

## Features

- **Live2D Avatar**: Custom Design Genius White model with mouth movement when speaking
- **Voice Chat**: Real-time voice conversations with LLM, ASR, and TTS
- **App Opening**: Open local Windows applications by voice command
- **Google Browsing**: Search Google or open any URL in your browser
- **Windows Desktop App**: Packaged as a `.exe` for easy desktop use

## Quick Start

1. Run the server:
   ```
   cd C:\Users\Aashi\Open-LLM-VTuber
   uv run run_server.py
   ```

2. Open your browser to: `http://localhost:12393`

3. Or use the Windows desktop shortcut: `C:\Users\Aashi\Desktop\Start Open-LLM-VTuber.bat`

## Custom Content

This repository includes your original assets:

- **Live2D Model**: `live2d-models/design_genius_white/` — Your Design Genius White avatar
- **Voice Sample**: `models/character_voice_sample.wav` — Your voice actor's voice reference

---

**Note**: `conf.yaml` contains your API keys and is gitignored — it stays on your machine only.