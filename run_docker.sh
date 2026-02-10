#!/bin/bash

# Simple script to run the FastAPI + VNC Docker container

set -e

echo "========================================="
echo "FastAPI + VNC Docker Setup"
echo "========================================="
echo ""

# Check if API key is set
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "⚠️  ANTHROPIC_API_KEY not set in environment"
    echo ""
    echo "Please set it with:"
    echo "  export ANTHROPIC_API_KEY=your-key-here"
    echo ""
    echo "Or create a .env file:"
    echo "  echo 'ANTHROPIC_API_KEY=your-key-here' > .env"
    echo ""
    read -p "Do you want to continue anyway? (y/N) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

echo "✅ Docker is running"
echo ""

# Build the image
echo "Building Docker image..."
docker-compose build

echo ""
echo "========================================="
echo "Starting FastAPI + VNC Container"
echo "========================================="
echo ""

# Start the container
docker-compose up -d

echo ""
echo "✨ Container started successfully!"
echo ""
echo "Waiting for services to be ready..."
sleep 5

echo ""
echo "========================================="
echo "Access Your Application"
echo "========================================="
echo ""
echo "Frontend:  http://localhost:8080/frontend.html"
echo "API Docs:  http://localhost:8000/docs"
echo "VNC:       http://localhost:6080/vnc.html"
echo ""
echo "========================================="
echo ""
echo "To view logs:"
echo "  docker-compose logs -f"
echo ""
echo "To stop:"
echo "  docker-compose down"
echo ""
echo "========================================="
