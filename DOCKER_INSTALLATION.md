# Docker Installation Guide

Complete guide to run the Computer Use Demo with Docker.

## Prerequisites

- Docker Desktop installed ([Download here](https://www.docker.com/products/docker-desktop))
- Docker Compose (included with Docker Desktop)
- Anthropic API key

## Quick Start with Docker

### Option 1: Using Docker Compose (Recommended)

```bash
# 1. Set your API key
export ANTHROPIC_API_KEY="your-api-key-here"

# 2. Start the application
docker-compose up

# 3. Open your browser
# Frontend: http://localhost:8080
# API Docs: http://localhost:8000/docs
# VNC: http://localhost:6080
```

### Option 2: Using Docker Run

```bash
# Build the image
docker build -f Dockerfile.fastapi -t computer-use-demo .

# Run the container
docker run -d \
  -p 8000:8000 \
  -p 8080:8080 \
  -p 5900:5900 \
  -p 6080:6080 \
  -e ANTHROPIC_API_KEY="your-api-key-here" \
  --name computer-use-demo \
  computer-use-demo
```

## Detailed Setup

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd computer-use-demo
```

### Step 2: Configure Environment Variables

Create a `.env` file in the project root:

```bash
# .env file
ANTHROPIC_API_KEY=your-api-key-here
API_PROVIDER=anthropic
WIDTH=1024
HEIGHT=768
```

**Important:** Add `.env` to your `.gitignore`:

```bash
echo ".env" >> .gitignore
```

### Step 3: Build the Docker Image

```bash
# Build using docker-compose
docker-compose build

# Or build manually
docker build -f Dockerfile.fastapi -t computer-use-demo .
```

### Step 4: Start the Application

```bash
# Start with docker-compose (detached mode)
docker-compose up -d

# Or start with docker run
docker run -d \
  -p 8000:8000 \
  -p 8080:8080 \
  -p 5900:5900 \
  -p 6080:6080 \
  --env-file .env \
  --name computer-use-demo \
  computer-use-demo
```

### Step 5: Access the Application

- **Frontend UI**: http://localhost:8080
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **VNC Viewer**: http://localhost:6080
- **Direct VNC**: `vnc://localhost:5900`

## Docker Compose Configuration

The `docker-compose.yml` file includes:

```yaml
services:
  fastapi-backend:
    build:
      context: .
      dockerfile: Dockerfile.fastapi
    ports:
      - "8000:8000"  # FastAPI backend
      - "8080:8080"  # Frontend
      - "5900:5900"  # VNC server
      - "6080:6080"  # noVNC web interface
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - API_PROVIDER=${API_PROVIDER:-anthropic}
      - WIDTH=${WIDTH:-1024}
      - HEIGHT=${HEIGHT:-768}
    volumes:
      - ./computer_use_demo.db:/home/computeruse/computer_use_demo.db
```

## Port Mapping

| Port | Service | Description |
|------|---------|-------------|
| 8000 | FastAPI | Backend API and WebSocket |
| 8080 | Frontend | Web UI |
| 5900 | VNC | Direct VNC connection |
| 6080 | noVNC | Browser-based VNC viewer |

## Volume Mounting

The Docker setup mounts:

- `./computer_use_demo.db` - Persistent database
- `./computer_use_demo` - Application code (for development)
- `./frontend.html` - Frontend file (for development)

## Docker Commands

### Start/Stop

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# Restart services
docker-compose restart

# Stop and remove volumes
docker-compose down -v
```

### View Logs

```bash
# View all logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View specific service logs
docker-compose logs fastapi-backend

# View last 100 lines
docker-compose logs --tail=100
```

### Execute Commands in Container

```bash
# Open bash shell
docker-compose exec fastapi-backend bash

# Run Python command
docker-compose exec fastapi-backend python check_database.py

# Check environment variables
docker-compose exec fastapi-backend env
```

### Rebuild After Changes

```bash
# Rebuild and restart
docker-compose up -d --build

# Force rebuild without cache
docker-compose build --no-cache
docker-compose up -d
```

## Development Mode

For development with hot-reload:

```bash
# docker-compose.yml with volume mounts
docker-compose up
```

Changes to Python files will automatically reload the FastAPI server.

## Production Deployment

### Build Production Image

```bash
# Build optimized image
docker build -f Dockerfile.fastapi -t computer-use-demo:latest .

# Tag for registry
docker tag computer-use-demo:latest your-registry/computer-use-demo:latest

# Push to registry
docker push your-registry/computer-use-demo:latest
```

### Run in Production

```bash
docker run -d \
  --name computer-use-demo \
  --restart unless-stopped \
  -p 8000:8000 \
  -p 8080:8080 \
  -p 5900:5900 \
  -p 6080:6080 \
  -e ANTHROPIC_API_KEY="your-api-key" \
  -v $(pwd)/computer_use_demo.db:/home/computeruse/computer_use_demo.db \
  computer-use-demo:latest
```

## Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs

# Check if ports are in use
lsof -i :8000
lsof -i :8080

# Remove old containers
docker-compose down
docker-compose up
```

### API Key Not Working

```bash
# Verify environment variable
docker-compose exec fastapi-backend env | grep ANTHROPIC

# Check .env file
cat .env

# Restart with new environment
docker-compose down
docker-compose up -d
```

### Database Issues

```bash
# Check database file
docker-compose exec fastapi-backend ls -la computer_use_demo.db

# Reset database
docker-compose down
rm computer_use_demo.db
docker-compose up -d
```

### VNC Not Connecting

```bash
# Check VNC process
docker-compose exec fastapi-backend ps aux | grep vnc

# Check VNC port
docker-compose exec fastapi-backend netstat -tuln | grep 5900

# Restart VNC
docker-compose restart
```

### Permission Issues

```bash
# Fix file permissions
sudo chown -R $USER:$USER .

# Or run as root (not recommended)
docker-compose exec -u root fastapi-backend bash
```

## Docker Image Sizes

- **Full Image** (~2GB): Includes Ubuntu, Python, VNC, desktop environment
- **FastAPI Only** (~1GB): Minimal image with just the backend

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ANTHROPIC_API_KEY` | (required) | Your Anthropic API key |
| `API_PROVIDER` | `anthropic` | AI provider (anthropic/bedrock/vertex) |
| `WIDTH` | `1024` | VNC display width |
| `HEIGHT` | `768` | VNC display height |
| `DISPLAY` | `:1` | X11 display number |
| `VNC_PORT` | `5900` | VNC server port |
| `NOVNC_PORT` | `6080` | noVNC web port |

## Health Checks

```bash
# Check if services are running
docker-compose ps

# Test backend API
curl http://localhost:8000/health

# Test frontend
curl http://localhost:8080

# Test VNC
curl http://localhost:6080
```

## Backup and Restore

### Backup Database

```bash
# Copy database from container
docker cp computer-use-demo:/home/computeruse/computer_use_demo.db ./backup.db

# Or if using volume mount
cp computer_use_demo.db backup.db
```

### Restore Database

```bash
# Copy database to container
docker cp ./backup.db computer-use-demo:/home/computeruse/computer_use_demo.db

# Or if using volume mount
cp backup.db computer_use_demo.db
docker-compose restart
```

## Multi-Container Setup

For scaling or separating services:

```yaml
# docker-compose.yml
version: '3.8'

services:
  backend:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
    depends_on:
      - vnc

  frontend:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./frontend.html:/usr/share/nginx/html/index.html

  vnc:
    build: .
    ports:
      - "5900:5900"
      - "6080:6080"
```

## Docker Networking

```bash
# List networks
docker network ls

# Inspect network
docker network inspect computer-use-demo_default

# Connect to network
docker network connect computer-use-demo_default other-container
```

## Cleanup

```bash
# Stop and remove containers
docker-compose down

# Remove images
docker rmi computer-use-demo

# Remove volumes
docker volume prune

# Remove everything
docker-compose down -v --rmi all
```

## Security Best Practices

1. **Never commit `.env` file**
   ```bash
   echo ".env" >> .gitignore
   ```

2. **Use secrets for production**
   ```bash
   docker secret create anthropic_key ./api_key.txt
   ```

3. **Run as non-root user** (already configured in Dockerfile)

4. **Limit container resources**
   ```yaml
   services:
     fastapi-backend:
       deploy:
         resources:
           limits:
             cpus: '2'
             memory: 4G
   ```

5. **Use read-only volumes where possible**
   ```yaml
   volumes:
     - ./frontend.html:/app/frontend.html:ro
   ```

## Performance Optimization

### Reduce Image Size

```dockerfile
# Use multi-stage builds
FROM python:3.11-slim as builder
# ... build steps ...

FROM python:3.11-slim
COPY --from=builder /app /app
```

### Cache Dependencies

```dockerfile
# Copy requirements first
COPY requirements.txt .
RUN pip install -r requirements.txt

# Then copy code
COPY . .
```

### Use .dockerignore

```
# .dockerignore
__pycache__
*.pyc
.git
.venv
computer_use_demo.db
.encryption_key
tests/
*.md
```

## CI/CD Integration

### GitHub Actions Example

```yaml
# .github/workflows/docker.yml
name: Docker Build

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Build Docker image
        run: docker build -f Dockerfile.fastapi -t computer-use-demo .
      - name: Run tests
        run: docker run computer-use-demo pytest
```

## Support

For Docker-specific issues:
- Check logs: `docker-compose logs`
- Verify ports: `docker-compose ps`
- Inspect container: `docker-compose exec fastapi-backend bash`
- Review Docker docs: https://docs.docker.com

## Next Steps

- ✅ Container running
- 📖 Read [README_SETUP.md](README_SETUP.md) for application usage
- 🔧 Configure environment variables
- 🚀 Deploy to production
