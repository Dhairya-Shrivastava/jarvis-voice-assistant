# Jarvis Voice Assistant

A Python voice-activated desktop assistant powered by **Google Gemini**, speech recognition, and text-to-speech. Say **"Jarvis"** to wake the assistant, open websites, play songs, fetch news headlines, or ask general questions.

## Features

- **Wake-Word Activation:** Listens continuously for `"Jarvis"` before executing commands.
- **AI Q&A (`google-genai`):** Answers general questions conversationally with responses formatted for text-to-speech.
- **Web Shortcuts:** Opens Google, YouTube, Instagram, and Spotify by voice.
- **Music Playback:** Plays tracks mapped in `musicLibrary.py` via `"Play <song>"`.
- **Live News Headlines:** Reads top Indian news headlines aloud using NewsAPI.
- **Voice Shutdown:** Stops cleanly when you say `"Stop"`, `"Exit"`, or `"Shut down"`.

## Project Structure

```text
jarvis-voice-assistant/
├── code.py            # Main voice loop, wake-word detection, and command router
├── client.py          # Google Gemini API integration
├── musicLibrary.py    # Dictionary mapping song names to YouTube URLs
├── requirements.txt   # Python dependencies
└── .gitignore
```

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/jarvis-voice-assistant.git](https://github.com/YOUR_USERNAME/jarvis-voice-assistant.git)
   cd jarvis-voice-assistant
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables**
   ```powershell
   setx GEMINI_API_KEY "your_gemini_api_key"
   setx NEWSAPI_KEY "your_newsapi_key"
   ```
   *(Restart your terminal after setting environment variables.)*

5. **Run Jarvis**
   ```bash
   python code.py
   ```

## Voice Commands

Say **"Jarvis"**, wait for **"Yes?"**, and speak a command:

| Command | Action |
| :--- | :--- |
| `"Open YouTube"` / `"Open Google"` | Opens the website in your default browser |
| `"Play blue"` | Plays the matching song from `musicLibrary.py` |
| `"Tell me the news"` | Reads the top 5 current headlines |
| `"What is machine learning?"` | Queries Google Gemini and speaks the answer |
| `"Stop"` / `"Exit"` | Shuts down the assistant |