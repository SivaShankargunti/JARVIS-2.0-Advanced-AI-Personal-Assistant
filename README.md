# ⚡ JARVIS 2.0 — Advanced AI Personal Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Gemini](https://img.shields.io/badge/Google_Gemini-2.0_Flash-orange?style=for-the-badge&logo=google)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green?style=for-the-badge)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)

**A voice-activated AI desktop assistant powered by Google Gemini, LangChain, and a sleek dark UI.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Project Structure](#-project-structure) • [API Keys](#-api-keys) • [Roadmap](#-roadmap)

</div>

---

## 🎬 Demo

> Type or speak — Jarvis listens, thinks, and responds with voice!

```
Hey Jarvis → Play Bahubali Telugu song
Hey Jarvis → What is the weather today?
Hey Jarvis → Open GitHub
Hey Jarvis → Search latest AI news
Hey Jarvis → Open Notepad
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎤 **Voice Input** | Speak to Jarvis using your microphone (Google Speech Recognition) |
| 🔊 **Voice Output** | Jarvis speaks back using pyttsx3 TTS |
| 🧠 **AI Brain** | Powered by Google Gemini 2.0 Flash LLM |
| 🎵 **YouTube Player** | Play any song or video by voice/text |
| 🌐 **Web Search** | DuckDuckGo search with results summary |
| 🖥 **App Launcher** | Open Notepad, Chrome, VS Code, Calculator and more |
| 🌤 **Weather** | Real-time weather via OpenWeatherMap API |
| 🧠 **Memory System** | Remembers your preferences across sessions |
| 🔗 **Quick Links** | One-command open for Gmail, GitHub, LinkedIn, Instagram |
| 📸 **Screenshot** | Capture screen on command |
| 🕐 **Time & Date** | Instant time and date queries |
| 💬 **Chat UI** | Beautiful dark-themed desktop interface with chat bubbles |

---

## 🖥 UI Preview

```
┌─────────────────────────────────────────────────────┐
│  ⚡ JARVIS 2.0                         ● READY  🕐  │
├──────────────┬──────────────────────────────────────┤
│ QUICK ACTIONS│  ⚡ Jarvis  12:30 PM                 │
│              │  Hello! I'm Jarvis 2.0...             │
│ 🎵 Play Music│                                      │
│ 🌤 Weather   │  👤 You  12:31 PM                    │
│ 🔍 Search    │  Play Bahubali Telugu song            │
│ 🕐 Time      │                                      │
│ 📅 Date      │  ⚡ Jarvis  12:31 PM                 │
│ 🖥 Notepad   │  ▶ Playing: Bahubali - Saahore...    │
│ 📸 Screenshot│                                      │
│              ├──────────────────────────────────────┤
│ MEMORY       │  [ Ask Jarvis anything... ] [🎤][Send]│
│ 🧠 View      └──────────────────────────────────────┘
│ 🗑 Clear     
└──────────────┘
```

---

## 🚀 Installation

### Prerequisites
- Python 3.10+
- VS Code (recommended)
- Microphone (for voice input)

### Step 1 — Clone the Repository
```bash
git clone https://github.com/shankarrajendran/jarvis2.git
cd jarvis2
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Configure API Keys
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_key_here
ELEVENLABS_API_KEY=your_elevenlabs_key_here
OPENWEATHER_API_KEY=your_openweather_key_here
```

### Step 4 — Run Jarvis
```bash
python main.py
```

---

## 🔑 API Keys

| Service | Where to Get | Free Tier |
|---|---|---|
| **Google Gemini** | [aistudio.google.com](https://aistudio.google.com) | ✅ Free |
| **OpenWeatherMap** | [openweathermap.org/api](https://openweathermap.org/api) | ✅ Free |
| **ElevenLabs** (optional) | [elevenlabs.io](https://elevenlabs.io) | ✅ 10k chars/month |

> 💡 Jarvis works without ElevenLabs — it uses the built-in pyttsx3 TTS by default.

---

## 📁 Project Structure

```
jarvis2/
│
├── main.py                  # 🚀 Entry point
├── config.py                # 🔑 API key loader
├── .env                     # 🔒 Your API keys (not committed)
├── requirements.txt         # 📦 Dependencies
│
├── core/
│   ├── llm_brain.py         # 🧠 Gemini AI integration
│   ├── speech_input.py      # 🎤 Voice → Text (Google STT)
│   ├── speech_output.py     # 🔊 Text → Voice (pyttsx3)
│   └── command_router.py    # 🔀 Routes commands to tools
│
├── tools/
│   ├── youtube_tool.py      # 🎵 YouTube search & play
│   ├── web_search_tool.py   # 🔍 DuckDuckGo search
│   ├── system_tool.py       # 🖥 App launcher & screenshot
│   └── weather_tool.py      # 🌤 Weather API
│
├── memory/
│   ├── vector_store.py      # 🧠 Memory save/recall
│   └── memories.json        # 💾 Persistent memory storage
│
└── ui/
    └── app.py               # 🖥 CustomTkinter dark UI
```

---

## 💬 Usage Examples

### Voice Commands
```
"Play Bahubali Telugu song"       → Opens YouTube with the song
"What's the weather today?"       → Shows current weather
"Open GitHub"                     → Opens your GitHub profile
"Open Gmail"                      → Opens Gmail inbox
"Search latest AI news"           → DuckDuckGo search results
"Open Notepad"                    → Launches Notepad
"Take a screenshot"               → Saves screenshot
"What time is it?"                → Tells current time
"Remember my favorite song is AR Rahman"  → Saves to memory
"What do you remember about me?"  → Recalls saved memories
```

### Quick Links (Pre-configured)
```
"Open Instagram"   → Your Instagram profile
"Open LinkedIn"    → Your LinkedIn profile  
"Open GitHub"      → Your GitHub profile
"Open Gmail"       → Gmail inbox
"Open Google"      → Google homepage
"Open YouTube"     → YouTube homepage
```

---

## 📦 Requirements

```txt
google-generativeai
langchain
langchain-google-genai
langgraph
openai-whisper
SpeechRecognition
pvporcupine
pvrecorder
elevenlabs
pyttsx3
chromadb
sentence-transformers
pyautogui
requests
beautifulsoup4
youtube-search-python
customtkinter
Pillow
python-dotenv
sounddevice
numpy
pygame
gtts
streamlit
```

---

## 🏗 Architecture

```
User Input (Voice / Text)
         ↓
   Speech Recognition
   (Google STT / Whisper)
         ↓
   Command Router
   (Keyword Matching)
         ↓
  ┌──────┴──────────────────────┐
  │                             │
Tool Execution            Gemini LLM Brain
(YouTube, Apps,           (Complex queries,
 Weather, Search)          Conversation)
  │                             │
  └──────────┬──────────────────┘
             ↓
       Memory System
       (JSON Store)
             ↓
     Response Generator
             ↓
     Text-to-Speech
     (pyttsx3 / ElevenLabs)
             ↓
          User
```

---

## 🗺 Roadmap

### ✅ Version 2.0 (Current)
- [x] Voice input & output
- [x] Google Gemini 2.0 Flash AI
- [x] YouTube player
- [x] Web search
- [x] App launcher
- [x] Weather integration
- [x] Memory system
- [x] Dark UI with chat bubbles
- [x] Quick action sidebar

### 🔄 Version 2.5 (In Progress)
- [ ] Wake word detection (Picovoice Porcupine)
- [ ] ElevenLabs natural voice
- [ ] Email reading & sending
- [ ] Calendar integration

### 🚀 Version 3.0 (Planned)
- [ ] Vision system (camera input)
- [ ] Autonomous AI agents (LangGraph)
- [ ] Smart home control
- [ ] Mobile app integration
- [ ] Personal knowledge base
- [ ] Multi-language support

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Shankar Rajendran**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/shankar-rajendran-9b1a32209/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/shankarrajendran)
[![Instagram](https://img.shields.io/badge/Instagram-Follow-E4405F?style=flat&logo=instagram)](https://www.instagram.com/shankar__.7/)

---

<div align="center">

⭐ **Star this repo if you found it helpful!** ⭐

*Built with ❤️ using Python, Google Gemini & CustomTkinter*

</div>
