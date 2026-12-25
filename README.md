# J.A.R.V.I.S. — Local Voice-Controlled AI Desktop Assistant

A modular Windows desktop assistant built in Python. J.A.R.V.I.S. pairs a **100% offline voice pipeline** (wake-word detection, multilingual speech-to-text, and neural text-to-speech) with **Google Gemini** for structured JSON intent routing, multi-turn conversation, and real-time screen analysis.

---

## Key Features

* **Offline Wake-Word Detection:** Listens continuously in the background for *"Hey Jarvis"* using `openwakeword` (`hey_jarvis_v0.1.onnx`).
* **Local Multilingual Speech-to-Text (STT):** Transcribes commands offline via `faster-whisper` (`whisper-small`, `int8` quantized on CPU, locked to `language="en"`) with Silero Voice Activity Detection (`vad_filter=True`).
* **Offline Neural Text-to-Speech (TTS):** Generates natural British English speech locally using `kokoro-onnx` (`bm_george`) and streams PCM audio directly through `pyaudio`.
* **Conversational Intent Routing & Screen Vision:**
  * Uses **`gemini-3.5-flash-lite`** in a stateful chat session (automatically resetting context after 15 minutes of inactivity) to classify commands into structured JSON actions or answer general questions.
  * Uses **`gemini-helium`** to capture (`PIL.ImageGrab`) and analyze the active display for visual Q&A and debugging, automatically deleting the temporary screenshot right after analysis.
* **Smart App Launcher & Window Focusing:** Scans `Program Files` and `AppData` on first boot to cache registered executables in `apps.json` (`path_scanner.py`). When opening an app, J.A.R.V.I.S. checks if it is already running (`psutil`, `pywin32`, `pywinauto`) and brings its window to the front instead of launching a duplicate instance.
* **YouTube Playback & Search:** Directly plays videos (`pywhatkit`) or opens YouTube search results in your default browser.
* **Windows System Controls & Background Alarms:** Adjusts master volume (`pycaw`), sets display brightness (`screen_brightness_control`), locks the workstation (`ctypes`), and schedules non-blocking background alarms (`alarm.mp3`) that can be silenced by pressing **`ESC`** (`pynput`).
* **Live Weather, Date & Time:** Fetches current Celsius temperature and sky conditions for any requested city via the OpenWeatherMap API and reports local date and time.
* **Standalone `.exe` Packaging:** Resolves bundled assets via `get_resource_path()` (`sys._MEIPASS`) for PyInstaller builds.

---

## Supported Commands & Actions

Say **"Hey Jarvis"**, wait for the chime and *"Yes sir"*, and speak a command. J.A.R.V.I.S. stays in active command mode for follow-up requests until you stay silent (returns to wake-word standby) or say **"bye"** (exits cleanly).

| Action | Example Voice Commands | Behavior |
| :--- | :--- | :--- |
| **`open_app`** | *"Open Chrome"*, *"Open Spotify"*, *"Open Calculator"* | Focuses or launches registered apps (`Calculator`, `Notepad`, `Command Prompt`, `Google Chrome`, `File Explorer`, `Snipping Tool`, `Spotify`) |
| **`play_youtube`** | *"Play Bohemian Rhapsody on YouTube"* | Opens and plays the top matching video via `pywhatkit` |
| **`search_youtube`** | *"Search YouTube for Python tutorials"* | Opens YouTube search results in your default browser |
| **`analyze_screen`** | *"Look at my screen and explain this error"* | Captures the display, analyzes it with Gemini Vision, speaks the summary, and deletes the temp screenshot |
| **`get_weather`** | *"What's the weather in Faisalabad?"* | Fetches live Celsius temperature and sky conditions from OpenWeatherMap |
| **`set_volume`** | *"Set volume to 50"*, *"Mute"* | Sets Windows master volume (`0`–`100%`) |
| **`set_brightness`** | *"Set brightness to 80"* | Sets display brightness (`0`–`100%`) |
| **`lock_pc`** | *"Lock the PC"* | Locks the Windows workstation immediately |
| **`set_alarm`** | *"Set an alarm for 7:30 AM"* | Schedules a background alarm in 24-hour `HH:MM` format (press `ESC` to stop when ringing) |
| **`get_time` / `get_date`** | *"What time is it?"*, *"What's today's date?"* | Speaks the current system time or date |
| **`general_chat`** | *"Explain binary search trees briefly"* | Answers general questions conversationally via Gemini |
| **Exit** | *"Goodbye Jarvis"*, *"Bye"* | Speaks farewell and terminates the assistant |

---

## Project Structure

```text
Jarvis-AI/
├── main.py                 # Entry point and wake -> listen -> route -> respond loop
├── brain.py                # Gemini JSON intent router and screen-capture vision handler
├── communication.py        # Offline audio I/O: openwakeword, faster-whisper, and kokoro-onnx
├── app_manager.py          # App launcher, window focus manager, YouTube, screenshot, and weather
├── path_scanner.py         # First-boot directory scanner that caches TARGET_PROGRAMS into apps.json
├── system_controls.py      # Windows volume, brightness, and workstation lock controls
├── alarm_engine.py         # Daemon alarm monitor with pygame playback and ESC key listener
├── config.py               # API key loader and first-run console setup (config.json)
├── utility.py              # Resource path resolver for script and PyInstaller modes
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
git clone [https://github.com/Ammar-cr/Jarvis-AI.git](https://github.com/Ammar-cr/Jarvis-AI.git)
cd Jarvis-AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install Python Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Download the Offline Voice & STT Models

Because the neural model weights exceed GitHub's 100 MB file limit, download them into the project root before running J.A.R.V.I.S.:

```powershell
# Kokoro TTS v1.0 model (~326 MB) & voice pack (~28 MB)
curl.exe -L -o kokoro-v1.0.onnx [https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx)
curl.exe -L -o voices-v1.0.bin [https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin)

# Faster-Whisper small local model (~484 MB)
mkdir whisper-small
curl.exe -L -o whisper-small\config.json [https://huggingface.co/Systran/faster-whisper-small/resolve/main/config.json](https://huggingface.co/Systran/faster-whisper-small/resolve/main/config.json)
curl.exe -L -o whisper-small\tokenizer.json [https://huggingface.co/Systran/faster-whisper-small/resolve/main/tokenizer.json](https://huggingface.co/Systran/faster-whisper-small/resolve/main/tokenizer.json)
curl.exe -L -o whisper-small\vocabulary.txt [https://huggingface.co/Systran/faster-whisper-small/resolve/main/vocabulary.txt](https://huggingface.co/Systran/faster-whisper-small/resolve/main/vocabulary.txt)
curl.exe -L -o whisper-small\model.bin [https://huggingface.co/Systran/faster-whisper-small/resolve/main/model.bin](https://huggingface.co/Systran/faster-whisper-small/resolve/main/model.bin)
```

### 4. Configure API Keys & Run

Start J.A.R.V.I.S.:

```powershell
python main.py
```

On first launch, if `config.json` does not exist, the console will prompt you to enter your **Google Gemini API key** and **OpenWeatherMap API key**, save them to `config.json`, and index your installed applications into `apps.json`.

---

## Building a Standalone Windows Executable

To package J.A.R.V.I.S. and all offline models into a standalone folder (`dist\Jarvis\Jarvis.exe`) with PyInstaller:

```powershell
pyinstaller --noconfirm --onedir --console --name "Jarvis" `
  --add-data "hey_jarvis_v0.1.onnx;." `
  --add-data "kokoro-v1.0.onnx;." `
  --add-data "voices-v1.0.bin;." `
  --add-data "whisper-small;whisper-small" `
  --add-data "ding.wav;." `
  --add-data "alarm.mp3;." `
  --collect-all kokoro_onnx `
  --collect-all espeakng_loader `
  --collect-all language_tags `
  --collect-all openwakeword `
  --collect-all faster_whisper `
  main.py
```

Copy `config.json` into `dist\Jarvis\` alongside `Jarvis.exe` (or let the `.exe` prompt you for your keys on first run).

---

## Author

**Ammar Ahmed Khan**