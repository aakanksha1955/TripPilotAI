
# ✈️ TripPilot AI

### Your Voice-First AI Travel Planning & Booking Assistant

TripPilot AI is an AI-powered autonomous travel assistant developed for **SEED Hackathon 2026 – No Screens**.

It allows users to plan and manage trips through natural language and voice commands, without navigating multiple screens.

## 🌍 Project Overview

TripPilot AI helps users search flights, explore hotels, discover activities, create trips, and manage bookings using an AI agent powered by Groq and Model Context Protocol (MCP).

The goal is to make travel planning simpler, faster, and more accessible through conversational interaction.

## ✨ Features

- 🎙️ Voice-based travel interaction
- 🤖 AI-powered travel assistant using Groq
- ✈️ Flight search
- 🏨 Hotel and accommodation search
- 🏖️ Activity discovery
- 📅 Trip creation and management
- 💳 Simulated booking management
- 🔄 Modify and cancel bookings
- 💰 Budget calculation and trip summaries
- 🧠 Conversation context retention
- 🛡️ Duplicate booking prevention

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Groq | AI language model |
| MCP | AI-to-tool communication |
| FastAPI | Voice application backend |
| SQLite | Database |
| HTML, CSS, JavaScript | Voice interface |
| Git & GitHub | Version control |
| Render | MCP server deployment |

## 🏗️ Architecture

1. User interacts with TripPilot AI through voice or text.
2. Speech recognition converts voice into text.
3. Groq-powered AI processes the request.
4. MCP connects the AI agent to travel tools.
5. Python tools handle flights, stays, activities and bookings.
6. SQLite stores trip and booking information.
7. The assistant returns a conversational response.

## 📂 Project Structure

```text
TripPilotAI/
│
├── server.py
├── agent.py
├── web_app.py
├── database.py
├── data.py
├── requirements.txt
├── README.md
│
├── tools/
│   ├── flights.py
│   ├── hotels.py
│   ├── activities.py
│   ├── trips.py
│   └── bookings.py
│
└── database/
    └── trippilot.db
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/aakanksha1955/TripPilotAI.git
cd TripPilotAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key to GitHub.

### 6. Run the voice application

```bash
python web_app.py
```

Open:

```text
http://127.0.0.1:8000
```

### 7. Run the MCP server locally

```bash
python server.py
```

## 🧪 Testing

The project includes testing for:

- Flight, hotel and activity search
- Trip creation
- Booking and cancellation
- Booking modification
- Trip summaries
- Duplicate booking prevention
- Voice interaction and conversation context

## ⚠️ Important Note

Flight, hotel and activity data are demonstration data. Booking operations are simulated and do not create real airline or hotel reservations.

The hosted MCP server may experience cold starts on free hosting.

## 🎯 Project Goal

To demonstrate how AI agents, voice interaction and MCP can simplify travel planning through a conversational, screen-light experience.

## 👩‍💻 Developed For

**SEED Hackathon 2026 – No Screens**

Built with Python, Groq, MCP and a vision for more accessible AI-powered travel.
