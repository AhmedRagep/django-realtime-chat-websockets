# Real-Time Chat App (Django & WebSockets)

A real-time chat web application built with **Django**, **Django Channels**, and **WebSockets**, enabling instant message delivery inside rooms without page reloads.

## Tutorial Series
- Part 1: [[click here](https://youtu.be/8GYdlm-Zbh4)]
- Part 2: [[click here](https://youtu.be/CMy02eOnAzA)]

## Features
- Instant real-time messaging via WebSockets.
- Room-based chat routing (`ws/chat/<room>/`).
- Asynchronous consumer handling with Django Channels.
- Scalable channel layer architecture (e.g., Redis).

## Tech Stack
- **Backend:** Python, Django, Django Channels
- **ASGI Server:** Daphne (or Uvicorn)
- **Channel Layer / Broker:** Redis (`channels-redis`)
- **Frontend:** HTML, CSS, JavaScript (WebSocket API)

## Installation & Setup

### Running with `uv` (Fast Alternative)

If you have [`uv`](https://docs.astral.sh/uv/) installed, you can set up the environment, install dependencies, and run commands quickly:

1. **Sync dependencies and create the virtual environment**
   ```bash
   uv sync

1. **Clone the repository**
   ```bash
   git clone [https://github.com/AhmedRagep/django-realtime-chat-websockets.git](https://github.com/AhmedRagep/django-realtime-chat-websockets.git)
   cd django-realtime-chat-websockets
   pip install uv
   uv venv
   uv pip install -r pyproject.toml
   uv run python manage.py migrate
   uv run python manage.py runserver
