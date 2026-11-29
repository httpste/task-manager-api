# AI Chatbot

A command-line chatbot built with Python to explore API integration and conversational AI.

## Features

- Chat completions API integration
- Conversation history
- JSON request and response handling
- Configurable model and endpoint

## Tech Stack

- Python
- REST API
- JSON
- GitHub Actions
- Unittest

## Getting Started

Requires Python 3.10 or later.

Configure the following environment variables:

- CHAT_API_KEY
- CHAT_ENDPOINT
- CHAT_MODEL

Run the application:

```bash
python app.py
```

## Running Tests

```bash
python -m unittest -v
```

The tests cover request payload construction. Live API access requires valid credentials.
