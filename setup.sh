#!/bin/bash

# Setup script for Physics Laws Comparison project
# This script installs the necessary dependencies for running manim animations

echo "🚀 Setting up Physics Laws Comparison Environment"
echo "=================================================="

# Check if running on Ubuntu/Debian
if command -v apt-get >/dev/null 2>&1; then
    echo "📦 Installing system dependencies for Ubuntu/Debian..."
    sudo apt update
    sudo apt install -y python3-pip python3-dev
    sudo apt install -y libpango1.0-dev libcairo2-dev pkg-config
    sudo apt install -y ffmpeg
elif command -v brew >/dev/null 2>&1; then
    echo "📦 Installing system dependencies for macOS..."
    brew install py3cairo ffmpeg pkg-config
elif command -v pacman >/dev/null 2>&1; then
    echo "📦 Installing system dependencies for Arch Linux..."
    sudo pacman -S python-pip cairo pango pkgconf ffmpeg
else
    echo "⚠️  Please install the following dependencies manually:"
    echo "   - Python 3.8+"
    echo "   - Cairo graphics library"
    echo "   - Pango text layout library"
    echo "   - pkg-config"
    echo "   - FFmpeg"
fi

# Install Python dependencies
echo "🐍 Installing Python dependencies..."
pip3 install --user -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "🎬 To run the full animation:"
echo "   manim -qh gravity_vs_coulomb_comparison.py GravityVsCoulombComparison"
echo ""
echo "💻 To run the simple text demo:"
echo "   python3 simple_physics_demo.py"
echo ""
echo "📚 Check PHYSICS_LAWS_README.md for detailed usage instructions"