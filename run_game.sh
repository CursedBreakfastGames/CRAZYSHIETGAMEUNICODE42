#!/bin/bash
# 🎮 LAUNCHER FOR MAXIMUM CHAOS

echo "🤮💀🔥 CRAZYSHIETGAMEUNICODE42 🔥💀🤮"
echo "=================================="
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "🎮 Controllers detected:"
ls /dev/input/js* 2>/dev/null || echo "  No controllers found - using keyboard!"

echo ""
echo "🚀 LAUNCHING THE MADNESS..."
echo ""

python3 crazy_game.py

echo ""
echo "👋 Thanks for playing!"
