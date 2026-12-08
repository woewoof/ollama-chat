# Ollama Chat — Local AI Desktop Application

A Python desktop chat application that connects to a locally running large language model through Ollama. The default model is `dolphin-llama3:8b`, and the interface is in Spanish.

## Features

- Dark desktop interface built with CustomTkinter.
- Local Ollama REST API integration and streamed NDJSON responses.
- Background thread for response generation and main-thread UI updates.
- In-memory conversation context and new-chat reset.
- Network and connection error handling.
- Modular separation of configuration, API client and UI components.

The sidebar conversation list is currently a visual placeholder. Conversations are not persisted between sessions. The project integrates an existing language model; it does not train one from scratch.

## Technologies

Python · CustomTkinter · Requests · Ollama · Dolphin Llama 3 · REST API

## Getting started

Requirements: Python 3.10 or newer with Tk support, [Ollama](https://ollama.com/) and sufficient resources to run the selected model.

1. Clone or download the repository and open a terminal in its root directory.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Download the model:

   ```bash
   ollama pull dolphin-llama3:8b
   ```

4. Make sure Ollama is running. If needed, start it in another terminal:

   ```bash
   ollama serve
   ```

5. Launch the desktop app:

   ```bash
   python main.py
   ```

The application sends requests to `http://localhost:11434/api/chat` by default. The model, system prompt and appearance can be configured in `config.py`. Local model outputs may be inaccurate; review them before relying on them.

## Project structure

```text
ollama-chat/
├── main.py
├── config.py
├── requirements.txt
├── core/
│   ├── __init__.py
│   └── api_client.py
└── ui/
    ├── __init__.py
    ├── app.py
    ├── chat_area.py
    ├── message_bubble.py
    └── sidebar.py
```

## Author

[Camila Malhue](https://github.com/woewoof) — Software development student, Chile.

Personal learning project exploring local generative AI and desktop application development.
