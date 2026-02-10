# File Descriptions

## Core Application Files

### `computer_use_demo/fastapi_app.py`
**Main backend application**
- FastAPI server with WebSocket support
- REST API endpoints for session management
- WebSocket handler for real-time message streaming
- Database integration for persistent storage
- Handles Claude API interactions through sampling loop

**Key Components:**
- Session CRUD operations
- Message history retrieval
- WebSocket streaming with callbacks
- Tool execution tracking
- VNC connection info endpoints

### `computer_use_demo/loop.py`
**Claude API sampling loop**
- Manages the agentic loop for Claude interactions
- Handles tool use and responses
- Implements prompt caching for efficiency
- Supports multiple AI providers (Anthropic, Bedrock, Vertex)
- Processes tool results and manages conversation flow

**Key Functions:**
- `sampling_loop()` - Main async loop for AI interactions
- `_response_to_params()` - Converts API responses to parameters
- `_inject_prompt_caching()` - Optimizes API calls with caching
- `_make_api_tool_result()` - Formats tool results for API

### `computer_use_demo/database.py`
**Database models and setup**
- SQLAlchemy ORM models
- Database initialization
- Session management

**Models:**
- `Session` - Chat session metadata
- `Message` - Individual messages in conversations
- `ToolExecution` - Tool use history and results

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

### `computer_use_demo/streamlit.py`
**Model configurations**
- Model definitions and capabilities
- Default token limits
- Tool version mappings
- Provider-specific settings

**Note:** Originally from Streamlit version, reused for configuration

### `frontend.html`
**Web user interface**
- Single-page application
- WebSocket client for real-time communication
- Session history sidebar
- VNC viewer integration
- Message display and input

**Features:**
- Auto-connect on page load
- Session switching
- Delete sessions
- Real-time message streaming
- Tool result display with images

### `serve_frontend.py`
**Simple HTTP server for frontend**
- Serves frontend.html on port 3000
- CORS enabled for development
- Minimal dependencies

## Tool Files

### `computer_use_demo/tools/base.py`
Base classes and types for tools

### `computer_use_demo/tools/bash.py`
Bash command execution tool

### `computer_use_demo/tools/computer.py`
Computer control tool (mouse, keyboard, screenshots)

### `computer_use_demo/tools/edit.py`
File editing tool

### `computer_use_demo/tools/collection.py`
Tool collection management

### `computer_use_demo/tools/run.py`
Tool execution runner

## Utility Files

### `check_database.py`
**Database inspection utility**
- Lists all sessions
- Shows message counts
- Displays tool executions
- Useful for debugging

### `start.sh`
**Application startup script**
- Checks for API key
- Installs dependencies if needed
- Starts backend and frontend
- Handles graceful shutdown

## Configuration Files

### `pyproject.toml`
Python project configuration and dependencies

### `ruff.toml`
Code linting and formatting rules

### `computer_use_demo/requirements.txt`
Python package dependencies

### `.gitignore`
Git ignore patterns
- Database files
- Encryption keys
- Python cache
- Virtual environments

### `.encryption_key`
**Auto-generated encryption key**
- Used for API key encryption
- Created on first run
- Must be kept secure
- Never commit to version control

## Database Files

### `computer_use_demo.db`
**SQLite database**
- Auto-created on first run
- Stores all sessions, messages, and tool executions
- Can be backed up/restored
- Never commit to version control

## Docker Files (Optional)

### `Dockerfile`
Docker container configuration for full application

### `Dockerfile.fastapi`
Docker container for FastAPI backend only

### `docker-compose.yml`
Multi-container Docker setup

### `run_docker.sh`
Docker startup script

## Test Files

### `tests/`
Test suite for the application
- `conftest.py` - Test configuration
- `loop_test.py` - Sampling loop tests
- `streamlit_test.py` - Streamlit component tests
- `tools/` - Tool-specific tests

## Documentation Files

### `README.md`
Original project README

### `README_SETUP.md`
Comprehensive setup and usage guide (this project)

### `FILE_DESCRIPTIONS.md`
This file - detailed file descriptions

### `CONTRIBUTING.md`
Contribution guidelines

### `LICENSE`
Project license

## Unused/Legacy Files

These files are from the original Streamlit version and may not be actively used:

### `DOCKER_QUICK_START.md`
Docker quick start guide (for original version)

### `DOCKER_SETUP.md`
Detailed Docker setup (for original version)

### `setup.sh`
Original setup script (may be outdated)

### `dev-requirements.txt`
Development dependencies (may be outdated)

## File Dependencies

```
fastapi_app.py
├── database.py (models)
├── encryption.py (API key security)
├── loop.py (Claude API)
├── streamlit.py (model configs)
├── vnc_manager.py (VNC info)
└── tools/ (computer use tools)

frontend.html
└── (standalone, no dependencies)

loop.py
├── tools/ (tool execution)
└── anthropic SDK

database.py
└── sqlalchemy

encryption.py
└── cryptography (Fernet)
```

## Import Graph

```
fastapi_app.py imports:
  - database (Session, Message, ToolExecution, get_db, init_db)
  - encryption (decrypt_api_key, encrypt_api_key)
  - loop (APIProvider, sampling_loop)
  - streamlit (MODEL_TO_MODEL_CONF, PROVIDER_TO_DEFAULT_MODEL_NAME)
  - tools (ToolResult)
  - vnc_manager (get_vnc_info)

loop.py imports:
  - tools (TOOL_GROUPS_BY_VERSION, ToolCollection, ToolResult, ToolVersion)
  - anthropic (API classes and types)

database.py imports:
  - sqlalchemy (ORM)

encryption.py imports:
  - cryptography.fernet (Fernet)

vnc_manager.py imports:
  - os (environment variables)
```

## Critical Files (Do Not Delete)

1. `computer_use_demo/fastapi_app.py` - Main backend
2. `computer_use_demo/loop.py` - AI interaction logic
3. `computer_use_demo/database.py` - Data persistence
4. `computer_use_demo/encryption.py` - Security
5. `frontend.html` - User interface
6. `computer_use_demo/tools/` - All tool files
7. `.gitignore` - Prevents committing sensitive data

## Safe to Delete (If Not Using)

1. Docker-related files (if not using Docker)
2. `tests/` (if not running tests)
3. Original README files (if using new README_SETUP.md)
4. `setup.sh` (if using start.sh instead)
