# Sri AI - Voice Activated Iron Man Style Assistant

[![Sri AI](https://img.shields.io/badge/Sri_AI-v2.0-green?logo=python)](https://github.com/srivardhan850/AETHER-JARVIS)

## 🚀 Overview
Sri AI is a **voice-activated AI assistant** inspired by JARVIS from Iron Man. Modular Python project with animated terminal HUD, speech recognition, command execution, and smart processing.

**Features**:
- **Wake word "Sri"** - Activates on voice.
- **Animated HUD** - Cinematic console interface (spinning status, borders).
- **Smart commands**: `my ip`, `scan my network`, `show processes`, `version`.
- **Cross-platform** - Windows/Linux (tasklist/ps).
- **Streaming output** - Real-time for nmap etc.

## 📁 Structure
```
spectre_ai/
├── main.py      - Core loop
├── voice.py     - Speech I/O
├── brain.py     - Command processing
├── executor.py  - System exec
├── ui.py        - HUD display
├── config.py    - Settings
└── README.md
```

## 🛠️ Setup & Run (Windows)
1. **Deps**:
```
pip install SpeechRecognition pyaudio pyttsx3 colorama
```
2. **Run**:
```
cd spectre_ai
python main.py
```
3. **Speak**:
 - **"Sri"** → Activate!
 - **"my ip"** → Your IP
 - **"scan my network"** → Local scan (install nmap)
 - **"exit"**

## 🎤 Voice Tips
- Loud/clear near mic.
- Quiet room.
- Test mic in Windows settings.

## 🔧 Tools
- **nmap**: `choco install nmap` for scans.
- **Metasploit**: Kali/WSL for `msfconsole`.

## 📖 License
MIT - Free to use/modify.

**Built by BLACKBOXAI**
