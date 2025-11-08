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

                    💩💩💩 EVERYBODY POOPS! 💩💩💩

EOF

echo ""
echo "  The Poop Squad:"
echo "  💩 ORANGE POOP  - Player 1 / Controller 1"
echo "  💩 GREEN POOP   - Player 2 / Controller 2"
echo "  💩 BLUE POOP    - Player 3 / Controller 3"
echo ""
echo "  Use ANALOG STICK or D-PAD + any face button!"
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
