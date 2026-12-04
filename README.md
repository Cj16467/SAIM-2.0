# S.A.I.M. 2.0
### Smart Artificial Intelligence Module — Personal AI Assistant

S.A.I.M. 2.0 is a Python-based personal AI assistant designed to provide conversational AI capabilities, voice interaction, and built-in offline functionality.

The application supports automatic operating-mode selection, allowing it to use cloud-based AI services when available and fall back to built-in offline commands when those services are unavailable.

The project was independently developed as a personal software engineering project to explore AI integration, modular application architecture, automation, and resilient application design.

---

## Features

### Automatic Operating Mode Selection
- Automatically determines whether online AI services are available.
- Uses cloud-based AI capabilities when a connection to the configured API is established.
- Falls back to offline functionality when online services are unavailable.

### Online Mode
- Integrates with the OpenAI API.
- Provides AI-powered conversational responses.
- Supports expanded capabilities through cloud-based AI services.

### Offline Mode
- Maintains core functionality without an internet connection or available cloud AI service.
- Includes built-in commands for:
  - Greetings and basic interaction.
  - Date and time retrieval.
  - Basic mathematical calculations.
  - Website navigation.

### Voice Interaction
- Includes optional voice-input functionality.
- Supports speech-related functionality through compatible Python libraries.

### Modular Architecture
- Separates assistant logic, configuration, and voice functionality.
- Designed to support future feature expansion and additional AI integrations.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| OpenAI API | Cloud-based AI integration |
| SpeechRecognition | Voice input |
| pyttsx3 | Text-to-speech functionality |
| python-dotenv | Environment configuration |

---

## Project Structure

```text
SAIM-2.0/
│
├── main.py
├── requirements.txt
├── README.md
│
└── saim/
    ├── __init__.py
    ├── assistant.py
    ├── config.py
    └── voice.py
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/cj16467/SAIM-2.0.git
cd SAIM-2.0
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment:

**macOS/Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Access

Create a `.env` file in the project directory and add your API key:

```env
OPENAI_API_KEY=your_api_key_here
```

Keep API credentials private. Never commit your `.env` file to GitHub.

### 5. Launch S.A.I.M.

```bash
python main.py
```

---

## Operating Modes

| Mode | Description |
|---|---|
| Online | Uses cloud-based AI services for conversational interaction. |
| Offline | Uses built-in commands when cloud AI services are unavailable. |
| Automatic | Selects the available operating mode based on service connectivity. |

**Note:** Offline mode currently relies on built-in commands rather than a locally hosted conversational language model.

---

## Development Goals

Future development may include:

- Local language model integration through Ollama.
- Expanded offline conversational capabilities.
- Additional voice-assistant functionality.
- More advanced command recognition.
- Expanded automation and system integrations.
- Improved error handling and service recovery.

---

## Development Philosophy

S.A.I.M. 2.0 is an independently developed project focused on exploring practical AI applications and software engineering concepts.

The project emphasizes modularity, accessibility, service availability, and the ability to maintain core functionality when external services become unavailable.

Development is ongoing, with new features and improvements introduced as the project evolves.

---

## Author

**Cordell Johnson**

Computer Science Student | AI & Software Development | Cybersecurity Research

GitHub: [@cj16467](https://github.com/cj16467)

---

*Built independently as a personal AI development project.*
