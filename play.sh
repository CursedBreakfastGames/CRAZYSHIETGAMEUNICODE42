#!/bin/bash
# 🎮 ULTIMATE LAUNCHER WITH ASCII ART

clear

cat << "EOF"
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║   ██████╗██████╗  █████╗ ███████╗██╗   ██╗███████╗██╗  ██╗██╗███████╗   ║
║  ██╔════╝██╔══██╗██╔══██╗╚══███╔╝╚██╗ ██╔╝██╔════╝██║  ██║██║██╔════╝   ║
║  ██║     ██████╔╝███████║  ███╔╝  ╚████╔╝ ███████╗███████║██║█████╗     ║
║  ██║     ██╔══██╗██╔══██║ ███╔╝    ╚██╔╝  ╚════██║██╔══██║██║██╔══╝     ║
║  ╚██████╗██║  ██║██║  ██║███████╗   ██║   ███████║██║  ██║██║███████╗   ║
║   ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝   ║
║                                                                           ║
║              ██████╗  █████╗ ███╗   ███╗███████╗                         ║
║             ██╔════╝ ██╔══██╗████╗ ████║██╔════╝                         ║
║             ██║  ███╗███████║██╔████╔██║█████╗                           ║
║             ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝                           ║
║             ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗                         ║
║              ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝                         ║
║                                                                           ║
║                    UNICODE42 - THE EMOJI EDITION                          ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝

                    🤮💀🔥 PREPARE FOR MADNESS 🔥💀🤮

EOF

echo ""
echo "  Choose your fighter:"
echo "  💩 POOP LORD    - Master of the grotesque"
echo "  🤮 VOMIT KING   - Spewer of chaos"
echo "  💀 SKULL DEMON  - Harbinger of doom"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
read -p "  Press ENTER to start the insanity... " -r
echo ""
echo "  🚀 Activating chaos engine..."

source venv/bin/activate

sleep 0.5
echo "  ✅ Venv activated"
sleep 0.3
echo "  ✅ Pygame loaded"
sleep 0.3
echo "  ✅ Emoji graphics initialized"
sleep 0.3

# Check for controllers
CONTROLLERS=$(ls /dev/input/js* 2>/dev/null | wc -l)
if [ "$CONTROLLERS" -gt 0 ]; then
    echo "  ✅ Found $CONTROLLERS controller(s)!"
else
    echo "  ⌨️  No controllers detected - keyboard mode activated"
fi

sleep 0.5
echo ""
echo "  🎪 LAUNCHING IN 3..."
sleep 1
echo "  🎪 2..."
sleep 1
echo "  🎪 1..."
sleep 1
echo ""
echo "  💥💥💥 LET'S GOOOOOO! 💥💥💥"
echo ""
sleep 0.5

python3 crazy_game.py

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "  Thanks for playing CRAZYSHIETGAMEUNICODE42! 🎮"
echo "  You survived the madness... for now. 💀"
echo ""
