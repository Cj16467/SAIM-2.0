# S.A.I.M. 2.0

**Smart Artificial Intelligence Module** — a cross-platform, voice-enabled personal AI assistant.

S.A.I.M. combines an OpenAI-powered conversational layer with optional speech input/output and practical tools for web search, weather, Wikipedia, browser launching, and simulated emergency education.

## Features

- Conversational AI through the OpenAI API
- Optional voice input with SpeechRecognition
- Spoken responses with pyttsx3
- Google and Bing web search
- Safari launching on macOS; default browser support elsewhere
- Current weather through Open-Meteo
- Wikipedia summaries
- Clearly labeled emergency practice scenarios
- Modular Python architecture intended for macOS, Windows, and Linux

## Requirements

- Python 3.10+
- An OpenAI API key
- Internet connection for the AI API and online tools
- Microphone for voice input (optional)

## Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd SAIM-2.0
```

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the API key

Copy `.env.example` to `.env`, then add your own OpenAI API key.

macOS / Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:

```text
OPENAI_API_KEY=your_real_key_here
```

**Never commit `.env` or publish your API key.** The `.gitignore` file excludes it.

### 5. Run S.A.I.M.

```bash
python main.py
```

Type `voice` to toggle voice input when the optional microphone dependencies are installed. Type `exit` to quit.

## Example requests

- "Search Google for current cybersecurity news."
- "Search Bing for Python voice assistant tutorials in Safari." (Safari browser selection is supported on macOS.)
- "What's the weather in Atlanta?"
- "Give me a Wikipedia summary of genetic algorithms."
- "Open python.org."
- "Run a simulated hurricane preparedness scenario."

## Platform notes

- Safari is an Apple browser, not a search engine. S.A.I.M. uses Google or Bing as the search provider and can open the results in Safari on macOS.
- On Windows and Linux, search results open in the default browser.
- SpeechRecognition's microphone support may require a platform-specific audio backend such as PyAudio. Text mode remains available without a microphone.
- `pyttsx3` relies on the host operating system's speech engine and may require additional system packages on Linux.

## Safety boundaries

The emergency module is an educational simulation. It does not monitor live disasters, verify evacuation routes, contact emergency services, or dispatch responders. For an actual emergency in the United States, call 911 and follow official local emergency-management and National Weather Service instructions.

## Current limitations / roadmap

This is the first clean foundation for S.A.I.M. 2.0. It is a local Python application that calls a cloud AI API; it is not yet a hosted web/mobile service. Future work can add a web interface, authenticated cloud backend, live official alert feeds, automated tests, and more desktop integrations.

## License

MIT
