# J.A.R.V.I.S. — Local Voice-Controlled AI Desktop Assistant

A modular, low-latency Windows desktop assistant built in Python. J.A.R.V.I.S. combines a **100% offline voice pipeline** (wake-word detection, speech-to-text, and neural text-to-speech) with **Google Gemini** for structured JSON intent routing, natural conversation, and real-time screen-capture analysis.

---

## Key Features

* **Offline Wake-Word Detection:** Listens continuously in the background for *"Hey Jarvis"* using `openwakeword` (`hey_jarvis_v0.1.onnx`) with minimal CPU overhead.
* **Local Speech-to-Text (STT):** Transcribes voice commands offline via `faster-whisper` (`whisper-base.en`, `int8` quantized on CPU) with Silero Voice Activity Detection (`vad_filter=True`).
* **Offline Neural Text-to-Speech (TTS):** Generates natural British English speech locally using `kokoro-onnx` (`bm_george`) and streams PCM audio directly through `pyaudio`—zero cloud TTS latency or temp audio files.
* **AI Intent Routing & Screen Vision:**
  * Uses **`gemini-3.5-flash-lite`** to classify spoken commands into structured JSON actions or answer general queries.
  * Uses **`gemini-helium`** to capture and analyze the active screen for visual Q&A and on-screen debugging.
* **Smart Application Discovery & Launcher:** Automatically indexes installed Windows applications on first run (`apps.json`) for instant voice-triggered launching.
* **Windows System Controls & Alarms:** Adjusts system controls, plays audio cues (`ding.wav`), and runs background alarms (`alarm.mp3`) without blocking the main voice loop.
* **Live Weather Updates:** Fetches current local weather conditions via the OpenWeatherMap API.
* **Standalone `.exe` Packaging:** Built with PyInstaller resource path resolution (`get_resource_path`) so the entire assistant and its local AI models can be bundled into a portable Windows build.

---

## Project Architecture

```text
PythonProject5/
├── main.py                 # Entry point and main wake -> listen -> route -> respond loop
├── brain.py                # Gemini JSON intent router and screen-capture vision handler
├── communication.py        # Offline audio I/O: openwakeword, faster-whisper, and kokoro-onnx
├── app_manager.py          # Application launching and OpenWeatherMap integration
├── path_scanner.py         # Windows directory scanner that caches app paths into apps.json
├── system_controls.py      # OS-level Windows hardware and system control actions
├── alarm_engine.py         # Background alarm scheduling and audio playback
├── config.py               # API key and user configuration loader/initializer
├── utility.py              # Path resolution helpers (supports both script and PyInstaller modes)
├── hey_jarvis_v0.1.onnx    # Wake-word ONNX model
├── ding.wav                # Wake-word acknowledgment sound
├── alarm.mp3               # Alarm ringtone
└── requirements.txt        # Python package dependencies
```

---

## Prerequisites

* **OS:** Windows 10 or Windows 11
* **Python:** Python 3.10 – 3.12
* **Hardware:** Working microphone and speakers/headphones
* **API Keys:**
  * [Google AI Studio API Key](https://aistudio.google.com/) (for Gemini intent routing and screen analysis)
  * [OpenWeatherMap API Key](https://openweathermap.org/api) (for weather queries)

---

## Installation & Setup

### 1. Clone the Repository & Create a Virtual Environment

```powershell
git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
cd <your-repo-name>
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install Python Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Download the Offline Voice & STT Models

Because the neural model weights exceed GitHub's 100 MB file limit, download them directly into the project root before running J.A.R.V.I.S.:

```powershell
# Kokoro TTS v1.0 model (~326 MB) & voice pack (~28 MB)
curl.exe -L -o kokoro-v1.0.onnx [https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx)
curl.exe -L -o voices-v1.0.bin [https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin)

# Faster-Whisper base.en local model (~148 MB)
mkdir whisper-base.en
curl.exe -L -o whisper-base.en\config.json [https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/config.json](https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/config.json)
curl.exe -L -o whisper-base.en\tokenizer.json [https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/tokenizer.json](https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/tokenizer.json)
curl.exe -L -o whisper-base.en\vocabulary.txt [https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/vocabulary.txt](https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/vocabulary.txt)
curl.exe -L -o whisper-base.en\model.bin [https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/model.bin](https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/model.bin)
```

### 4. Configure API Keys

Run `python main.py` once to generate `config.json` automatically via console prompts, or create `config.json` manually in the project root:

```json
{
  "gemini_key": "YOUR_GEMINI_API_KEY",
  "weather_key": "YOUR_OPENWEATHERMAP_API_KEY",
  "city": "YourCity"
}
```

---

## Usage

Start the assistant:

```powershell
python main.py
```

Once J.A.R.V.I.S. announces that systems are online, say **"Hey Jarvis"**, wait for the confirmation chime, and speak a command:

* **App Launching:** *"Open Chrome"*, *"Launch Visual Studio Code"*, *"Open Calculator"*
* **Screen Analysis:** *"Look at my screen and explain this error"*, *"What's on my screen right now?"*
* **Alarms:** *"Set an alarm for 7:30 AM"*
* **Weather:** *"What's the weather like today?"*
* **System Controls:** *"Increase the volume"*, *"Mute audio"*, *"Take a screenshot"*
* **General Assistant:** *"Explain binary search trees briefly"*

---

## Building a Standalone Windows Executable

To package J.A.R.V.I.S. with all offline models into a standalone folder (`dist\Jarvis\Jarvis.exe`) using PyInstaller:

```powershell
pyinstaller --noconfirm --onedir --console --name "Jarvis" `
  --add-data "hey_jarvis_v0.1.onnx;." `
  --add-data "kokoro-v1.0.onnx;." `
  --add-data "voices-v1.0.bin;." `
  --add-data "whisper-base.en;whisper-base.en" `
  --add-data "ding.wav;." `
  --add-data "alarm.mp3;." `
  --collect-all kokoro_onnx `
  --collect-all espeakng_loader `
  --collect-all language_tags `
  --collect-all openwakeword `
  --collect-all faster_whisper `
  main.py
```

Place `config.json` inside `dist\Jarvis\` alongside `Jarvis.exe` before launching.

---

## Author

**Ammar Ahmed Khan**