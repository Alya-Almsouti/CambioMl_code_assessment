#!/bin/bash

# Computer Use Demo - Startup Script

echo "🚀 Starting Computer Use Demo..."
echo ""

# Check if ANTHROPIC_API_KEY is set
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "❌ Error: ANTHROPIC_API_KEY environment variable is not set"
    echo ""
    echo "Please set your API key:"
    echo "  export ANTHROPIC_API_KEY='your-api-key-here'"
    echo ""
    echo "Or add it to your ~/.zshrc or ~/.bashrc:"
    echo "  echo 'export ANTHROPIC_API_KEY=\"your-api-key-here\"' >> ~/.zshrc"
    echo "  source ~/.zshrc"
    exit 1
fi

echo "✅ API key found"
echo ""

# Check if dependencies are installed
if ! python -c "import fastapi" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r computer_use_demo/requirements.txt
    echo ""
fi

echo "🔧 Starting backend server..."
echo "   Backend will run on: http://localhost:8000"
echo "   API docs available at: http://localhost:8000/docs"
echo ""

# Start backend in background
uvicorn computer_use_demo.fastapi_app:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Wait for backend to start
sleep 2

echo "🌐 Starting frontend server..."
echo "   Frontend will run on: http://localhost:3000"
echo ""

# Start frontend in background
python serve_frontend.py &
FRONTEND_PID=$!

# Wait a moment
sleep 1

echo "✨ Application is ready!"
echo ""
echo "📱 Open your browser to: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

# Wait for Ctrl+C
trap "echo ''; echo '🛑 Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo '✅ Stopped'; exit 0" INT

# Keep script running
wait
