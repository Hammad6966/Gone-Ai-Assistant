<p align="center">
  <img src="https://img.shields.io/badge/STATUS-ONLINE-00ff00?style=for-the-badge&labelColor=black" alt="Status"/>
  <img src="https://img.shields.io/badge/PYTHON-3.10+-blue?style=for-the-badge&logo=python&logoColor=white&labelColor=black" alt="Python"/>
  <img src="https://img.shields.io/badge/AI-GEMINI-8E44AD?style=for-the-badge&logo=google&logoColor=white&labelColor=black" alt="AI"/>
</p>

<h1 align="center">
  🔮 G.O.N.E.
</h1>

<p align="center">
  <b>General Operations Neural Engine</b><br/>
  <i>Your Personal Voice-Controlled AI Assistant with Iron Man-Style Security</i>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&pause=1000&color=00FF00&center=true&vCenter=true&width=435&lines=Voice+Activated+System+Control;AI+Powered+by+Google+Gemini;Biometric+Lock+Shield+Protection;Your+Commands.+My+Actions." alt="Typing SVG"/>
</p>

---

## 🎭 What is G.O.N.E.?

**G.O.N.E.** is a cinematic, voice-controlled desktop AI assistant inspired by J.A.R.V.I.S. from Iron Man. It combines:

- 🎙️ **Voice Recognition** — Speak naturally, and G.O.N.E. listens
- 🧠 **AI Brain** — Powered by Google Gemini for intelligent responses
- 🛡️ **Security Shield** — Full-screen lockdown requiring voice password
- ⚡ **System Automation** — Control apps, browse the web, and more

---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 🔐 **Security Shield** | Full-screen black lock overlay - unlock with voice password "hard life" |
| 🎤 **Voice Commands** | Natural language processing for all interactions |
| 🌐 **Web Control** | Open websites, search Google, play YouTube videos |
| 💻 **App Launcher** | Launch any application by voice |
| ⌨️ **Typing & Keyboard** | Voice-to-text typing and keyboard shortcuts |
| 🪟 **Window Snapping** | Snap windows left/right/maximize - Iron Man style |
| 📝 **Memory Notes** | Voice-activated note taking and recall |
| ⏱️ **Timer** | Set countdown timers by voice |
| 🔋 **System Status** | Check battery, diagnostics, and system health |
| 🎯 **Visual Click** | Find and click on screen elements |

---

## 🎬 Demo Commands

```
🗣️ "Hey Gone, play lofi music"          → Opens YouTube & searches
🗣️ "Search for Python tutorials"         → Google search
🗣️ "Open Chrome"                         → Launches app
🗣️ "Snap left"                           → Windows snaps left
🗣️ "Remind me to drink water"            → Saves note
🗣️ "What's my status?"                   → System diagnostics
🗣️ "Lock"                                → Activates Shield lockdown
```

---

## 🛠️ Installation

### Prerequisites
- Python 3.10+
- Microphone
- Windows OS
- Google Gemini API Key

### Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/gone-assistant.git
cd gone-assistant

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

1. Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_api_key_here
```

2. Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

---

## 🏃 Running G.O.N.E.

```bash
python main.py
```

Or use the batch file:
```bash
start_gone.bat
```

---

## 📁 Project Structure

```
gone-assistant/
├── main.py              # Entry point & lock/unlock flow
├── shield.py            # Full-screen security overlay
├── requirements.txt     # Dependencies
├── core/
│   ├── brain.py         # Command processing logic
│   ├── listener.py      # Voice recognition
│   └── speaker.py       # Text-to-speech
├── actions/
│   ├── browser.py       # Web automation
│   └── system.py        # System control
└── config/
    └── persona.py       # AI personality configuration
```

---

## 🔒 Security Features

### Shield Lock System
- **Full-screen black overlay** blocks all access
- **Voice password authentication** — speak "hard life" to unlock
- **Emergency override** — Rapidly press ESC 5 times within 2 seconds
- **Keyboard input backup** — Type password if voice fails

---

## 🎨 Customization

Edit `config/persona.py` to customize:
- `USER_NAME` — What G.O.N.E. calls you
- `BOT_NAME` — Name of your assistant
- `LOCATION` — Your location for contextual responses
- `SYSTEM_INSTRUCTIONS` — AI personality and behavior

---

## 🔧 Tech Stack

| Technology | Purpose |
|------------|---------|
| `SpeechRecognition` | Voice input |
| `pyttsx3` | Text-to-speech |
| `google-generativeai` | AI responses via Gemini |
| `pyautogui` | System automation |
| `selenium` | Web automation |
| `tkinter` | Security shield UI |

---

## ⚠️ Known Limitations

- Windows only (uses Windows-specific commands)
- Requires active microphone
- Internet needed for Gemini AI responses
- Some commands require Chrome browser

---

## 🚧 Roadmap

- [ ] Add face recognition unlock
- [ ] Spotify integration
- [ ] Email reading/sending
- [ ] Calendar integration
- [ ] Multi-monitor support
- [ ] Custom wake word

---

## 📜 License

MIT License — Feel free to use, modify, and distribute.

---

<p align="center">
  <i>"I am G.O.N.E. — Your Systems. My Command."</i>
</p>

<p align="center">
  Made with 🖤 and Python
</p>
