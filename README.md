# Author: Alya almsouti
Video Link: https://www.loom.com/share/f788e6608bf548ec88b034c86f1c9172 

## Architecture

### Backend (FastAPI)
- **WebSocket Server** - Real-time bidirectional communication
- **SQLite Database** - Persistent storage for sessions, messages, and tool executions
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
│   ├── streamlit.py             # Streamlit original code (UNMODIFIED)
│   ├── vnc_manager.py           # VNC connection management
│   └── tools/                   # Computer use tools  (UNMODIFIED)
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


## Installation

### Option 1: Local Installation

#### 1. Clone the repository

```bash
git clone git@github.com:Alya-Almsouti/CambioMl_code_assessment.git
cd computer-use-demo
```

#### 2. Set up api key for claude

```bash
# Add to your ~/.zshrc or ~/.bashrc for permanent use
export ANTHROPIC_API_KEY="your-api-key-here"
```

#### 3. run Docker

```bash
bash run_docker.sh
```

#### 4. Access the application

- Frontend: http://localhost:8080
- Backend API: http://localhost:8000
- VNC Viewer: http://localhost:6080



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

### Database Location

The SQLite database is created at `./computer_use_demo.db` by default.

### Encryption Key

The encryption key is auto-generated at `./.encryption_key` on first run.




### Database Inspection

```bash
python check_database.py
```

## Security Notes

- API keys are encrypted at rest using Fernet encryption
- Encryption key is stored in `.encryption_key` (keep secure!)
- Add `.encryption_key` to `.gitignore`
- Never commit `computer_use_demo.db` to version control



# File Descriptions

## Core Application Files

### `computer_use_demo/fastapi_app.py`
**Main backend application**
- FastAPI server with WebSocket support
- REST API endpoints for session management
- WebSocket handler for real-time message streaming
- Database integration for persistent storage
- Handles Claude API interactions through sampling loop

### `computer_use_demo/loop.py`
**Claude API sampling loop**
- Manages the agentic loop for Claude interactions
- Handles tool use and responses
- Implements prompt caching for efficiency
- Supports multiple AI providers (Anthropic, Bedrock, Vertex)
- Processes tool results and manages conversation flow


### `computer_use_demo/database.py`
**Database models and setup**
- SQLAlchemy ORM models
- Database initialization
- Session management


### `computer_use_demo/encryption.py`
**API key encryption**
- Fernet symmetric encryption
- Secure key generation and storage
- Encrypt/decrypt functions for API keys

### `computer_use_demo/vnc_manager.py`
**VNC connection management**
- Detects VNC server configuration
- Provides connection URLs for noVNC
- Manages display environment variables


### `frontend.html`
**Web user interface**
- Single-page application
- WebSocket client for real-time communication
- Session history sidebar
- VNC viewer integration
- Message display and input

### `serve_frontend.py`
**Simple HTTP server for frontend**
- Serves frontend.html on port 3000
- CORS enabled for development
- Minimal dependencies
