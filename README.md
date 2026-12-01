# Real-Time Chat App (Django & WebSockets)

A real-time chat web application built with **Django**, **Django Channels**, and **WebSockets**, enabling instant message delivery inside rooms without page reloads.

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

1. **Clone the repository**
   ```bash
   git clone [https://github.com/AhmedRagep/django-realtime-chat-websockets.git](https://github.com/AhmedRagep/django-realtime-chat-websockets.git)
   cd django-realtime-chat-websockets
