# J.A.R.V.I.S. — Windows Voice-Controlled Assistant

J.A.R.V.I.S. is a Python desktop assistant for Windows. It listens for a wake word, transcribes commands locally, routes requests through Google Gemini, and speaks responses using a local text-to-speech model. Gemini and OpenWeatherMap features require an internet connection and API keys.

## Features

- Local wake-word detection with `openwakeword` and `hey_jarvis_v0.1.onnx`.
- Local speech recognition with Faster-Whisper (`whisper-base.en`) and local speech output with Kokoro (`bm_george`, British English).
- Gemini-powered conversation, command routing, and screen-image analysis.
- Application launching, YouTube search/playback, weather, date/time, alarms, PC locking, and volume/brightness controls.
- Optional Windows executable packaging with PyInstaller.

## Requirements

- Windows 10 or 11.
- Python and the packages listed in `requirements.txt`.
- A microphone and speakers or headphones.
- A Google Gemini API key. An OpenWeatherMap API key is only needed for weather requests.
- The local voice model files listed in the setup steps below.

## Setup

Run these commands in PowerShell:

```powershell
git clone https://github.com/Ammar-cr/Jarvis-AI.git
cd Jarvis-AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Download the local models

Download these files into the repository root. The wake-word model and audio files are already included in the repository; the larger Kokoro and Whisper model files are not.

```powershell
curl.exe -L -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx
curl.exe -L -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin

New-Item -ItemType Directory -Force whisper-base.en | Out-Null
curl.exe -L -o whisper-base.en\config.json https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/config.json
curl.exe -L -o whisper-base.en\tokenizer.json https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/tokenizer.json
curl.exe -L -o whisper-base.en\vocabulary.txt https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/vocabulary.txt
curl.exe -L -o whisper-base.en\model.bin https://huggingface.co/Systran/faster-whisper-base.en/resolve/main/model.bin
```

### Configure API keys

Start the assistant from the repository directory:

```powershell
python main.py
```

On the first launch, J.A.R.V.I.S. prompts in the console for the Gemini API key and the OpenWeatherMap API key, then saves them in `config.json` in the current working directory. It does **not** ask for a city, and no city setting is used. For a weather request, say the city in the command, for example, “What is the weather in London?” The weather key is only used for weather requests.

The local voice models must be downloaded before the first launch; the assistant loads them during startup, before it can prompt for keys.

## Run and use

Launch `python main.py`, wait for the startup message, then say **“Hey Jarvis”**. After the chime and “Yes sir,” speak a command. Examples:

- “Open Chrome” or “Open Calculator”
- “Play Bohemian Rhapsody on YouTube” or “Search YouTube for Python tutorials”
- “What is the weather in Toronto?”
- “What time is it?” or “What is today’s date?”
- “Set an alarm for 7:30 AM” — alarms use local time; press **Esc** to silence a ringing alarm.
- “Set the volume to 40,” “Mute the audio,” “Set brightness to 70,” or “Lock my PC”
- “Look at my screen and explain this error”
- Ask a general question or say “bye” to exit

Weather requires a city name in the spoken request. The screen-analysis command captures the current screen and sends the image with your question to Gemini.

On first startup, the application also scans common Windows application folders and creates `apps.json` for application lookup. The scan only covers the directories and application names configured in `path_scanner.py`.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Wake/listen/route/respond loop and supported actions |
| `communication.py` | Wake-word detection, local speech recognition, and local speech output |
| `brain.py` | Gemini command routing, conversation, and screen analysis |
| `config.py` | Reads or prompts for the two API keys |
| `app_manager.py` | App launching, YouTube, weather, date/time, and screenshots |
| `path_scanner.py` | Builds and reads the local `apps.json` application registry |
| `alarm_engine.py` | Background alarm scheduling and playback |
| `system_controls.py` | Windows lock, volume, and brightness controls |
| `utility.py` | Resolves bundled resource paths for PyInstaller |
| `requirements.txt` | Python package versions |
| `hey_jarvis_v0.1.onnx`, `ding.wav`, `alarm.mp3` | Wake-word model and audio assets tracked in the repository |

## Build a Windows executable

After downloading the local models and installing the dependencies, run this from the repository root in PowerShell:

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

The executable is created under `dist\Jarvis`. Run it with `dist\Jarvis` as the working directory so the generated `config.json` and `apps.json` are stored there.

## Author

**Ammar Ahmed Khan**