#!/bin/bash

echo "🚀 Starting PDF Merge Tool Web Server"
echo "======================================"

# Check if we're in the web directory
if [ ! -f "app.py" ]; then
    echo "❌ Please run this script from the web directory:"
    echo "   cd web"
    echo "   ./run_server.sh"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "../venv" ]; then
    echo "❌ Virtual environment not found. Please run from the main directory first:"
    echo "   cd .."
    echo "   python3 -m venv venv"
    echo "   source venv/bin/activate"
    echo "   pip install -r requirements.txt"
    echo "   cd web"
    echo "   ./run_server.sh"
    exit 1
fi

# Activate virtual environment
source ../venv/bin/activate

# Check if required packages are installed
python -c "import flask, flask_cors" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📦 Installing additional web dependencies..."
    pip install Flask Flask-CORS
fi

echo ""
echo "🌐 Starting web server..."
echo "   URL: http://localhost:5000"
echo "   Press Ctrl+C to stop"
echo ""

# Run the Flask app
python app.py