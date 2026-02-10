# Computer Use Demo - FastAPI + Frontend

A web-based interface for Claude's computer use capabilities with persistent chat history and VNC desktop integration.

## Features

- 🖥️ **VNC Desktop Integration** - Real-time virtual desktop viewing
- 💬 **Persistent Chat History** - All conversations saved to SQLite database
- 🔐 **Encrypted API Keys** - Secure storage of Anthropic API keys
- 📝 **Session Management** - Create, load, and delete chat sessions
- 🛠️ **Tool Execution** - Real-time tool use and results display
- 🎨 **Modern UI** - Clean, responsive web interface

## Architecture

### Backend (FastAPI)
- **WebSocket Server** - Real-time bidirectional communication
- **SQLite Database** - Persistent storage for sessions, messages, and tool executions
- **Claude API Integration** - Handles AI model interactions
- **VNC Manager** - Manages virtual desktop connections

### Frontend (HTML/JavaScript)
- **Single Page Application** - No framework dependencies
- **WebSocket Client** - Real-time message streaming
- **Session History** - Browse and load previous conversations
- **VNC Viewer** - Embedded noVNC client

## File Structure

```
.
├── computer_use_demo/
│   ├── __init__.py              # Package initialization
│   ├── database.py              # SQLAlchemy models and database setup
│   ├── encryption.py            # API key encryption/decryption
│   ├── fastapi_app.py          # Main FastAPI application and WebSocket handler
│   ├── loop.py                  # Claude API sampling loop
│   ├── streamlit.py             # Model configurations (reused from original)
│   ├── vnc_manager.py           # VNC connection management
│   └── tools/                   # Computer use tools (bash, computer, edit, etc.)
│       ├── base.py
│       ├── bash.py
│       ├── computer.py
│       ├── edit.py
│       └── ...
├── frontend.html                # Web UI (single file)
├── serve_frontend.py            # Simple HTTP server for frontend
├── computer_use_demo.db         # SQLite database (auto-created)
├── .encryption_key              # Encryption key (auto-generated)
└── requirements.txt             # Python dependencies

```

## Prerequisites

- Python 3.11+
- Anthropic API key
- VNC server running (for desktop features)

## Installation

### Option 1: Local Installation

#### 1. Clone the repository

```bash
git clone <your-repo-url>
cd computer-use-demo
```

#### 2. Install dependencies

```bash
pip install -r computer_use_demo/requirements.txt
```

#### 3. Set up environment variables

```bash
# Add to your ~/.zshrc or ~/.bashrc
export ANTHROPIC_API_KEY="your-api-key-here"

# Reload your shell
source ~/.zshrc  # or source ~/.bashrc
```

### Option 2: Docker Installation (Recommended)

#### 1. Clone the repository

```bash
git clone <your-repo-url>
cd computer-use-demo
```

#### 2. Set your API key

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

#### 3. Start with Docker Compose

```bash
docker-compose up -d
```

#### 4. Access the application

- Frontend: http://localhost:8080
- Backend API: http://localhost:8000
- VNC Viewer: http://localhost:6080

**For detailed Docker instructions, see [DOCKER_INSTALLATION.md](DOCKER_INSTALLATION.md)**

## Running the Application

### Option 1: Quick Start (Recommended)

```bash
# Terminal 1: Start the backend
uvicorn computer_use_demo.fastapi_app:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Start the frontend server
python serve_frontend.py

# Open browser to: http://localhost:3000
```

### Option 2: Development Mode

```bash
# Backend with auto-reload
uvicorn computer_use_demo.fastapi_app:app --reload --port 8000

# Frontend (any HTTP server)
python -m http.server 3000
```

## Usage

### Creating a Session

1. Open http://localhost:3000 in your browser
2. A new session is automatically created on page load
3. Start chatting with Claude

### Loading Previous Sessions

1. Check the left sidebar for "Chat History"
2. Click any session to load its conversation
3. Continue the conversation or start a new one

### Deleting Sessions

1. Hover over a session in the history
2. Click the red "Delete" button
3. Confirm deletion

### Using the VNC Desktop

1. The VNC viewer appears on the right side
2. Claude can interact with the desktop using computer use tools
3. You can see real-time desktop changes

## API Endpoints

### REST API

- `POST /sessions` - Create a new session
- `GET /sessions` - List all active sessions
- `GET /sessions/{session_id}` - Get session details
- `GET /sessions/{session_id}/messages` - Get session messages
- `PUT /sessions/{session_id}` - Update session configuration
- `DELETE /sessions/{session_id}` - Delete a session
- `GET /health` - Health check

### WebSocket

- `WS /sessions/{session_id}/stream` - Real-time message streaming

## Database Schema

### Sessions Table
- `id` - Unique session identifier
- `api_key` - Encrypted Anthropic API key
- `provider` - AI provider (anthropic/bedrock/vertex)
- `model` - Model name
- `created_at` - Session creation timestamp
- `last_activity` - Last message timestamp
- `is_active` - Session status

### Messages Table
- `id` - Message ID
- `session_id` - Foreign key to sessions
- `role` - Message role (user/assistant)
- `content` - Message content (JSON)
- `created_at` - Message timestamp

### Tool Executions Table
- `id` - Execution ID
- `session_id` - Foreign key to sessions
- `tool_use_id` - Tool use identifier
- `tool_name` - Name of the tool
- `output` - Tool output
- `error` - Error message (if any)
- `base64_image` - Screenshot data (if applicable)

## Configuration

### Model Settings

Edit `computer_use_demo/streamlit.py` to modify:
- Available models
- Default output tokens
- Tool versions
- Thinking budget

### Database Location

The SQLite database is created at `./computer_use_demo.db` by default.

### Encryption Key

The encryption key is auto-generated at `./.encryption_key` on first run.

## Troubleshooting

### "Invalid API Key" Error

```bash
# Verify your API key is set
echo $ANTHROPIC_API_KEY

# If empty, set it:
export ANTHROPIC_API_KEY="your-key-here"
```

### WebSocket Connection Failed

- Ensure the backend is running on port 8000
- Check firewall settings
- Verify CORS is enabled

### Chat History Not Loading

- Check database file exists: `ls computer_use_demo.db`
- Verify database permissions
- Check backend logs for errors

### VNC Not Showing

- Ensure VNC server is running on port 5900
- Check noVNC is accessible on port 6080
- Verify DISPLAY environment variable

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
ruff check .
ruff format .
```

### Database Inspection

```bash
python check_database.py
```

## Security Notes

- API keys are encrypted at rest using Fernet encryption
- Encryption key is stored in `.encryption_key` (keep secure!)
- Add `.encryption_key` to `.gitignore`
- Never commit `computer_use_demo.db` to version control

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

See LICENSE file for details.

## Support

For issues and questions:
- Check the troubleshooting section
- Review backend logs: `uvicorn` output
- Check browser console for frontend errors

## Acknowledgments

Built on top of Anthropic's computer use demo, enhanced with:
- FastAPI backend
- Persistent storage
- Modern web UI
- Session management
