"""
Sound Effects - espeak voice and sound generation
"""

import subprocess
import random


class SoundManager:
    """Manages all game sound effects"""

    def __init__(self):
        # Check if espeak is available
        try:
            subprocess.run(['espeak', '--version'], capture_output=True, check=True)
            self.espeak_available = True
            print("🔊 espeak detected - sound effects enabled!")
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.espeak_available = False
            print("🔇 espeak not found - no voice effects")

    def _speak(self, text, speed=175, pitch=50):
        """Speak text using espeak in background"""
        if not self.espeak_available:
            return

        try:
            # Run espeak in background (non-blocking)
            subprocess.Popen(
                ['espeak', '-s', str(speed), '-p', str(pitch), text],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass  # Silently fail if espeak errors

    def poop_collected(self):
        """Random poop collection sounds"""
        phrases = [
            "poop!",
            "shit!",
            "dookie!",
            "turd acquired!",
            "brown gold!",
            "stinky treasure!",
            "dung collected!",
            "feces!",
            "number two!",
            "crap!"
        ]
        text = random.choice(phrases)
        pitch = random.randint(40, 80)
        speed = random.randint(160, 200)
        self._speak(text, speed, pitch)

    def shit_thrown(self):
        """Throwing sound"""
        phrases = [
            "yeet!",
            "fire!",
            "take this!",
            "bombs away!",
            "incoming!",
            "eat shit!",
            "catch!",
            "woosh!"
        ]
        text = random.choice(phrases)
        pitch = random.randint(60, 90)
        speed = random.randint(180, 220)
        self._speak(text, speed, pitch)

    def hit_enemy(self):
        """Hit sound"""
        phrases = [
            "boom!",
            "smack!",
            "direct hit!",
            "gotcha!",
            "owned!",
            "rekt!",
            "bullseye!",
            "critical shit!",
            "headshot!",
            "destroyed!"
        ]
        text = random.choice(phrases)
        pitch = random.randint(30, 60)
        speed = random.randint(200, 240)
        self._speak(text, speed, pitch)

    def player_died(self):
        """Death/respawn sound"""
        phrases = [
            "oh no!",
            "oof!",
            "damn!",
            "wasted!",
            "rip!",
            "you died!",
            "game over man!",
            "respawn!"
        ]
        text = random.choice(phrases)
        pitch = random.randint(20, 40)
        speed = random.randint(150, 180)
        self._speak(text, speed, pitch)

    def double_jump(self):
        """Double jump sound"""
        phrases = [
            "double!",
            "boosted!",
            "extra jump!",
            "up up!",
            "air jump!",
            "spring!"
        ]
        text = random.choice(phrases)
        pitch = random.randint(70, 99)
        speed = random.randint(220, 260)
        self._speak(text, speed, pitch)

    def poop_stolen(self):
        """Steal poop sound"""
        phrases = [
            "yoink!",
            "mine now!",
            "stolen!",
            "gimme that!",
            "jacked!",
            "robbery!",
            "heist!",
            "snatched!"
        ]
        text = random.choice(phrases)
        pitch = random.randint(50, 80)
        speed = random.randint(190, 230)
        self._speak(text, speed, pitch)

    def game_start(self):
        """Game start sound"""
        self._speak("Let's go!", speed=180, pitch=60)
