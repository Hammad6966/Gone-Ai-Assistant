# Eon - The Ultimate AI Desktop Assistant 🤖

**Eon** is a fully offline, privacy-focused AI assistant inspired by J.A.R.V.I.S. Built with Python, it uses **Llama 3.2** for intelligence and **Edge TTS** for a hyper-realistic voice. It is designed to serve its creator, **Hammad Anwar**.

## 🚀 Features

* **Offline Intelligence:** Powered by `Ollama` (Llama 3.2), Eon thinks locally without sending data to the cloud.
* **Hyper-Realistic Voice:** Uses Microsoft Edge Neural TTS for human-like speech (British/American accents).
* **Instant Action ("The Fast Lane"):**
    * Opens apps instantly (0.1s delay).
    * Controls YouTube (Play, Pause, Next Video).
    * Scrolls screen & types text.
    * Closes specific tabs or windows intelligently.
* **Visual Vision:** Can "see" the screen to click specific buttons (e.g., "Open 2nd video").
* **Personality:** Admiring, loyal, and fully aware of its creator's bio.

## 🛠️ Tech Stack

* **Core:** Python 3.10+
* **Brain:** Ollama (Llama 3.2 - 3B Parameters)
* **Voice:** `edge-tts` (Neural Speech)
* **Ears:** `SpeechRecognition`
* **Vision:** `pyautogui`, `opencv`
* **Automation:** `pywhatkit`, `os`

## 📦 Installation

1.  **Clone the Repo:**
    ```bash
    git clone https://github.com/YourUsername/Eon-Assistant.git
    cd Eon-Assistant
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: You need `ollama`, `edge-tts`, `pygame`, `pyautogui`, `pywhatkit`, `SpeechRecognition`, `pyaudio`)*

3.  **Setup the Brain:**
    Download Ollama from [ollama.com](https://ollama.com) and pull the model:
    ```bash
    ollama run llama3.2
    ```

4.  **Run Eon:**
    ```bash
    python main.py
    ```

## 🛡️ "Hard Life" Security Protocol
Eon is protected by a custom biometric/password shield. Only the Creator (Hammad Anwar) can access the core functions.

---
*Built with ❤️ by Hammad Anwar (Teqfork)*
