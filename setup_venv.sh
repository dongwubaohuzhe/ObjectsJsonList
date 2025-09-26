#!/bin/bash
# Setup script for creating and activating a Python virtual environment

set -e  # Exit on any error

echo "Setting up Python virtual environment..."

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
else
    echo "Virtual environment already exists."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements (if any)
if [ -f "requirements.txt" ]; then
    echo "Installing requirements..."
    pip install -r requirements.txt
else
    echo "No requirements.txt found, skipping package installation."
fi

echo ""
echo "Setup complete! Virtual environment is ready."
echo "To activate the virtual environment manually, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run the script:"
echo "  python combine_objects.py input_file.jsonl"
echo ""
echo "To deactivate the virtual environment when done:"
echo "  deactivate"
