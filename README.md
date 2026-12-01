
<div align="center">
  <h1>🤖 MyJarvis — AI Voice & Automation Assistant</h1>
  <p>A personal Python-based voice assistant powered by <b>Google Gemini AI</b> and <b>Neural Text-to-Speech</b>, inspired by Iron Man's J.A.R.V.I.S.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Google_Gemini_AI-8E75B2?style=for-the-badge&logo=google-gemini&logoColor=white" />
  <img src="https://img.shields.io/badge/Edge_TTS-0078D7?style=for-the-badge&logo=microsoft-edge&logoColor=white" />
  <img src="https://img.shields.io/badge/OS-Windows-00A4EF?style=for-the-badge&logo=windows&logoColor=white" />
</div>

---

## ✨ Key Features

- **🧠 Conversational AI (Gemini Powered):** Falls back to Google Gemini for natural, witty, context-aware conversations whenever a command isn't a built-in automation task.
- **🎙️ Natural Neural Voice + Caching:** Uses Microsoft Edge's `en-GB-RyanNeural` voice via `edge-tts` (with Hindi `hi-IN-MadhurNeural` support) and caches generated `.mp3` responses locally using MD5 hashing for instant playback on repeated phrases.
- **🗣️ Indian-English Speech Recognition:** Listens via microphone using Google Speech Recognition (`en-in`).
- **⚙️ Desktop & Web Automation:** Captures screenshots, plays local music, searches Wikipedia, opens websites, tells jokes, and handles system power controls.
- **🪪 Custom Identity:** Dynamically change and persist the assistant's name via `assistant_name.txt`.

---

## 🎤 Supported Voice Commands

| Voice Command | Action |
| :--- | :--- |
| `"time"` / `"date"` | Speaks the current system time or date |
| `"wikipedia <topic>"` | Fetches and reads a 2-sentence Wikipedia summary |
| `"play music <song>"` | Plays a matching (or random) track from your `Music` folder |
| `"open youtube"` / `"open google"` | Opens YouTube or Google in your default browser |
| `"screenshot"` | Captures the screen and saves it to `Pictures\screenshot.png` |
| `"tell me a joke"` | Reads out a random programming joke |
| `"change your name"` | Lets you rename the assistant and saves it locally |
| `"who made you"` | Reveals the creator Easter egg |
| `"shutdown"` / `"restart"` | Shuts down or restarts the Windows PC |
| `"offline"` / `"exit"` | Puts the assistant to sleep and exits the loop |
| *Anything else* | Handled conversationally by **Google Gemini AI** |

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **AI Engine:** `google-genai` (Gemini API)
- **Speech-to-Text:** `SpeechRecognition`, `PyAudio`
- **Text-to-Speech:** `edge-tts`, `playsound`, `asyncio`, `hashlib`
- **Automation & Utilities:** `pyautogui`, `wikipedia`, `pyjokes`, `webbrowser`, `os`, `datetime`

---

## 🚀 Installation & Setup

### 1. Clone the repository
```bash
git clone [https://github.com/KiafAhmadKhan/myjarvis.git](https://github.com/KiafAhmadKhan/myjarvis.git)
cd myjarvis

## Install dependencies
pip install SpeechRecognition pyaudio wikipedia pyautogui pyjokes edge-tts playsound==1.2.2 google-genai

## Add your Gemini API Key
Open the main Python file and replace the placeholder with your Google AI Studio API key:
GEMINI_API_KEY = "your_actual_api_key_here"
(Tip: Keep your API key private and never commit your real key to a public repository.)

## Run Jarvis
python myjarvis.py
(Replace main.py with your actual .py filename if different.)

👨‍💻 Author
Kaif Ahmad Khan
