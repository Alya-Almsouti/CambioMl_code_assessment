# Quick Start Guide

## 🚀 Get Running in 3 Steps

### Local Installation

#### 1. Set Your API Key

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

#### 2. Run the Startup Script

```bash
./start.sh
```

#### 3. Open Your Browser

```
http://localhost:3000
```

### Docker Installation (Recommended)

#### 1. Set Your API Key

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

#### 2. Start Docker Compose

```bash
docker-compose up -d
```

#### 3. Open Your Browser

```
http://localhost:8080
```

That's it! 🎉

---

## Manual Start (Alternative)

If the script doesn't work:

```bash
# Terminal 1 - Backend
uvicorn computer_use_demo.fastapi_app:app --reload --port 8000

# Terminal 2 - Frontend  
python serve_frontend.py

# Browser
open http://localhost:3000
```

---

## Docker Commands

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart
```

---

## First Time Setup

```bash
# 1. Install dependencies
pip install -r computer_use_demo/requirements.txt

# 2. Set API key permanently (add to ~/.zshrc)
echo 'export ANTHROPIC_API_KEY="your-key"' >> ~/.zshrc
source ~/.zshrc

# 3. Run
./start.sh
```

---

## What You Get

- ✅ Chat with Claude
- ✅ Computer use tools
- ✅ VNC desktop viewer
- ✅ Persistent chat history
- ✅ Session management

---

## Troubleshooting

**"Invalid API Key"**
```bash
echo $ANTHROPIC_API_KEY  # Should show your key
```

**"Port already in use"**
```bash
# Kill existing processes
lsof -ti:8000 | xargs kill
lsof -ti:3000 | xargs kill
```

**"Module not found"**
```bash
pip install -r computer_use_demo/requirements.txt
```

---

## Stopping the App

Press `Ctrl+C` in the terminal where you ran `./start.sh`

Or manually:
```bash
# Find and kill processes
ps aux | grep uvicorn
ps aux | grep serve_frontend
kill <PID>
```

---

## Next Steps

- 📖 Read [README_SETUP.md](README_SETUP.md) for detailed documentation
- 📁 Check [FILE_DESCRIPTIONS.md](FILE_DESCRIPTIONS.md) to understand the codebase
- 🐙 Follow [GITHUB_SETUP.md](GITHUB_SETUP.md) to push to GitHub

---

## Key URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **VNC Viewer**: http://localhost:6080 (if VNC is running)

---

## Common Tasks

**View database**
```bash
python check_database.py
```

**Check logs**
```bash
# Backend logs appear in terminal 1
# Frontend logs appear in terminal 2
```

**Reset everything**
```bash
rm computer_use_demo.db
rm .encryption_key
./start.sh
```
