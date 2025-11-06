#!/bin/bash

# Cursia AI - Installation Script
echo "🚀 Installing Cursia AI - OCR & NLP Application"
echo "================================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3."
    exit 1
fi

echo "✅ Python 3 and pip3 are installed"

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Python dependencies installed successfully"
else
    echo "❌ Failed to install Python dependencies"
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    cp env_template.txt .env
    echo "✅ .env file created. Please edit it with your API keys."
else
    echo "✅ .env file already exists"
fi

# Check for Tesseract (optional)
if command -v tesseract &> /dev/null; then
    echo "✅ Tesseract is installed"
else
    echo "⚠️  Tesseract is not installed (optional for OCR)"
    echo "   To install Tesseract:"
    echo "   - macOS: brew install tesseract"
    echo "   - Ubuntu: sudo apt-get install tesseract-ocr"
    echo "   - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki"
fi

echo ""
echo "🎉 Installation completed!"
echo ""
echo "Next steps:"
echo "1. Edit the .env file with your API keys:"
echo "   - GROQ_API_KEY=your_groq_key_here"
echo "   - HUGGINGFACE_API_KEY=your_hf_token_here"
echo ""
echo "2. Run the application:"
echo "   streamlit run app.py"
echo ""
echo "3. Open your browser to: http://localhost:8501"
echo ""
echo "Happy coding! 🚀"
