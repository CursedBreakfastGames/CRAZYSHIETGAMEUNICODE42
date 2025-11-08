#!/usr/bin/env python3
"""
🤮💀🔥 CRAZYSHIETGAMEUNICODE42 🔥💀🤮
The most insane emoji platformer ever created!
"""

import pygame
import random
import math
from dataclasses import dataclass
from typing import List, Tuple

# Initialize Pygame
pygame.init()
pygame.joystick.init()

# Constants
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080
FPS = 60
GRAVITY = 0.8
JUMP_POWER = -18
MOVE_SPEED = 8
MAX_FALL_SPEED = 20
AUTO_SCROLL_SPEED = 3  # Endless scrolling to the right!

# Colors (for backgrounds and effects)
BLACK = (0, 0, 0)
BLOOD_RED = (139, 0, 0)
TOXIC_GREEN = (57, 255, 20)
PURPLE_HAZE = (148, 0, 211)
VOMIT_YELLOW = (218, 165, 32)

# Emoji sizes
EMOJI_SIZE = 80
PLATFORM_EMOJI_SIZE = 50
PARTICLE_SIZE = 30


@dataclass
class Particle:
    """Insane particle effects"""
    x: float
    y: float
    vx: float
    vy: float
    emoji: str
    lifetime: int
    rotation: float = 0
    rotation_speed: float = 0


@dataclass
class Laser:
    """SPACE LASERS!"""
    x: float
    y: float
    vx: float
    vy: float
    owner: int  # Which player shot it
    lifetime: int = 120


@dataclass
class ThrowableShit:
    """THROWABLE SHIT PROJECTILES!"""
    x: float
    y: float
    vx: float
    vy: float
    owner: int  # Which player threw it
    rotation: float = 0
    on_ground: bool = False


class Player:
    """Grotesque emoji player characters"""

    def __init__(self, x, y, emoji, color, controls):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.emoji = emoji
        self.color = color
        self.controls = controls
        self.on_ground = False
        self.width = EMOJI_SIZE
        self.height = EMOJI_SIZE
        self.jumping = False
        self.double_jump_available = True
        self.squish = 1.0  # For squash and stretch animation
        self.rotation = 0
        self.trail = []
        self.score = 0
        self.power_up = None
        self.power_up_timer = 0
        self.laser_cooldown = 0  # Space laser shooting
        self.throw_cooldown = 0  # Shit throwing
        self.held_shit = 0  # How many shits you're carrying
        self.shoot_pressed = False
        self.throw_pressed = False

    def update(self, keys, joysticks, lasers, throwables):
        """Update player physics and movement"""
        # Handle input
        move_x = 0
        jump_pressed = False
        shoot_pressed_now = False
        throw_pressed_now = False

        # Keyboard controls
        if self.controls['type'] == 'keyboard':
            if keys[self.controls['left']]:
                move_x -= 1
            if keys[self.controls['right']]:
                move_x += 1
            if keys[self.controls['jump']]:
                jump_pressed = True
            if keys[self.controls.get('shoot', pygame.K_SPACE)]:
                shoot_pressed_now = True
            if keys[self.controls.get('throw', pygame.K_e)]:
                throw_pressed_now = True

        # Controller controls
        elif self.controls['type'] == 'controller':
            controller_id = self.controls['controller_id']
            if controller_id < len(joysticks):
                joy = joysticks[controller_id]
                # Left stick
                axis_x = joy.get_axis(0)
                if abs(axis_x) > 0.3:
                    move_x = 1 if axis_x > 0 else -1

                # D-pad (hat)
                if joy.get_numhats() > 0:
                    hat = joy.get_hat(0)
                    if hat[0] != 0:
                        move_x = hat[0]

                # Jump buttons (A/B - buttons 0,1)
                num_buttons = joy.get_numbuttons()
                if num_buttons > 0 and joy.get_button(0):
                    jump_pressed = True
                if num_buttons > 1 and joy.get_button(1):
                    jump_pressed = True

                # Shoot laser (X button - button 2)
                if num_buttons > 2 and joy.get_button(2):
                    shoot_pressed_now = True

                # Throw shit (Y button - button 3)
                if num_buttons > 3 and joy.get_button(3):
                    throw_pressed_now = True

                # Triggers for shooting too (RT/LT)
                if joy.get_numaxes() > 4:
                    if joy.get_axis(4) > 0.5 or joy.get_axis(5) > 0.5:
                        shoot_pressed_now = True

        # Apply movement
        self.vx = move_x * MOVE_SPEED

        # Jumping
        if jump_pressed and not self.jumping:
            if self.on_ground:
                self.vy = JUMP_POWER
                self.on_ground = False
                self.jumping = True
                self.double_jump_available = True
            elif self.double_jump_available:
                self.vy = JUMP_POWER * 0.8
                self.double_jump_available = False
                self.jumping = True

        if not jump_pressed:
            self.jumping = False

        # Apply gravity
        self.vy += GRAVITY
        if self.vy > MAX_FALL_SPEED:
            self.vy = MAX_FALL_SPEED

        # Update position
        self.x += self.vx
        self.y += self.vy

        # Squash and stretch animation
        if abs(self.vy) > 5:
            self.squish = 0.7 + (abs(self.vy) / 50)
        else:
            self.squish += (1.0 - self.squish) * 0.2

        # Rotation while in air
        if not self.on_ground:
            self.rotation += self.vx * 2
        else:
            self.rotation *= 0.8

        # Trail effect
        self.trail.append((self.x, self.y, self.rotation))
        if len(self.trail) > 8:
            self.trail.pop(0)

        # Power-up timer
        if self.power_up_timer > 0:
            self.power_up_timer -= 1
        else:
            self.power_up = None

        # Cooldown timers
        if self.laser_cooldown > 0:
            self.laser_cooldown -= 1
        if self.throw_cooldown > 0:
            self.throw_cooldown -= 1

        # SHOOT SPACE LASER!
        if shoot_pressed_now and not self.shoot_pressed and self.laser_cooldown == 0:
            # Create laser projectile
            laser_speed = 15
            direction = 1 if move_x >= 0 else -1  # Shoot in facing direction
            if move_x == 0:
                direction = 1  # Default right
            lasers.append(Laser(self.x, self.y, laser_speed * direction, 0, id(self)))
            self.laser_cooldown = 20  # Cooldown 20 frames
            self.score += 5  # Points for shooting!

        self.shoot_pressed = shoot_pressed_now

        # THROW SHIT!
        if throw_pressed_now and not self.throw_pressed and self.throw_cooldown == 0 and self.held_shit > 0:
            # Throw shit projectile
            throw_speed_x = 12
            throw_speed_y = -8
            direction = 1 if move_x >= 0 else -1
            if move_x == 0:
                direction = 1
            throwables.append(ThrowableShit(self.x, self.y, throw_speed_x * direction, throw_speed_y, id(self)))
            self.held_shit -= 1
            self.throw_cooldown = 30
            self.score += 10

        self.throw_pressed = throw_pressed_now

    def draw(self, screen, font, trail_font):
        """Draw the grotesque character"""
        # Draw trail
        for i, (tx, ty, trot) in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)) * 0.3)
            trail_surf = trail_font.render(self.emoji, True, (*self.color, alpha))
            trail_surf.set_alpha(alpha)
            rect = trail_surf.get_rect(center=(int(tx), int(ty)))
            screen.blit(trail_surf, rect)

        # Draw main character with squash and stretch
        emoji_surf = font.render(self.emoji, True, self.color)
        # Apply rotation and squish
        width = int(EMOJI_SIZE * self.squish)
        height = int(EMOJI_SIZE / self.squish)
        scaled = pygame.transform.scale(emoji_surf, (width, height))
        rotated = pygame.transform.rotate(scaled, self.rotation)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        screen.blit(rotated, rect)

        # Power-up indicator
        if self.power_up:
            indicator_font = pygame.font.SysFont('Noto Color Emoji', 30)
            power_surf = indicator_font.render(self.power_up, True, (255, 255, 255))
            screen.blit(power_surf, (self.x - 15, self.y - 60))

        # Shit counter
        if self.held_shit > 0:
            shit_font = pygame.font.SysFont('Noto Color Emoji', 25)
            shit_text = "💩" * min(self.held_shit, 5)  # Show up to 5 shit emojis
            shit_surf = shit_font.render(shit_text, True, (255, 255, 255))
            screen.blit(shit_surf, (self.x - 30, self.y + 40))


class Platform:
    """Platform made of emojis"""

    def __init__(self, x, y, width, emoji_type):
        self.x = x
        self.y = y
        self.width = width
        self.height = 40
        self.emoji_type = emoji_type
        self.moving = False
        self.move_range = 0
        self.move_speed = 0
        self.original_x = x
        self.original_y = y

    def update(self):
        """Update platform position if moving"""
        if self.moving:
            self.x += self.move_speed
            if abs(self.x - self.original_x) > self.move_range:
                self.move_speed *= -1

    def draw(self, screen, font):
        """Draw platform as a row of emojis"""
        emoji_count = int(self.width / PLATFORM_EMOJI_SIZE)
        for i in range(emoji_count):
            emoji_surf = font.render(self.emoji_type, True, (255, 255, 255))
            screen.blit(emoji_surf, (self.x + i * PLATFORM_EMOJI_SIZE, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class PowerUp:
    """Insane power-ups"""

    def __init__(self, x, y, power_type):
        self.x = x
        self.y = y
        self.power_type = power_type
        self.emoji = power_type
        self.bobble = 0
        self.collected = False

    def update(self):
        self.bobble += 0.1

    def draw(self, screen, font):
        if not self.collected:
            y_offset = math.sin(self.bobble) * 10
            emoji_surf = font.render(self.emoji, True, (255, 255, 255))
            screen.blit(emoji_surf, (self.x, self.y + y_offset))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, 50, 50)


class CrazyGame:
    """Main game class - pure insanity"""

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("💩💩💩 CRAZYSHIETGAMEUNICODE42 💩💩💩")
        self.clock = pygame.time.Clock()

        # Load emoji font
        self.font = pygame.font.SysFont('Noto Color Emoji', EMOJI_SIZE)
        self.platform_font = pygame.font.SysFont('Noto Color Emoji', PLATFORM_EMOJI_SIZE)
        self.particle_font = pygame.font.SysFont('Noto Color Emoji', PARTICLE_SIZE)
        self.trail_font = pygame.font.SysFont('Noto Color Emoji', 60)
        self.ui_font = pygame.font.SysFont('monospace', 24, bold=True)

        # Initialize controllers
        self.joysticks = []
        for i in range(pygame.joystick.get_count()):
            joy = pygame.joystick.Joystick(i)
            joy.init()
            self.joysticks.append(joy)
            print(f"🎮 Controller {i} connected: {joy.get_name()}")

        # Create players - EVERYBODY GETS POOP EMOJI!
        self.players = [
            Player(200, 500, "💩", (255, 100, 0), {  # ORANGE POOP
                'type': 'controller' if len(self.joysticks) > 0 else 'keyboard',
                'controller_id': 0,
                'left': pygame.K_a,
                'right': pygame.K_d,
                'jump': pygame.K_w
            }),
            Player(400, 500, "💩", (0, 255, 100), {  # GREEN POOP
                'type': 'controller' if len(self.joysticks) > 1 else 'keyboard',
                'controller_id': 1,
                'left': pygame.K_LEFT,
                'right': pygame.K_RIGHT,
                'jump': pygame.K_UP
            }),
            Player(600, 500, "💩", (100, 100, 255), {  # BLUE POOP
                'type': 'controller' if len(self.joysticks) > 2 else 'keyboard',
                'controller_id': 2,
                'left': pygame.K_j,
                'right': pygame.K_l,
                'jump': pygame.K_i
            })
        ]

        # Give everyone starting shit to throw!
        for player in self.players:
            player.held_shit = 3

        # Create insane level
        self.platforms = self.create_insane_level()
        self.power_ups = []
        self.spawn_power_ups()

        # Particles
        self.particles = []

        # Combat systems
        self.lasers = []  # Space lasers!
        self.throwables = []  # Thrown shit!
        self.shit_pickups = []  # Shit to pick up

        # Auto-scrolling camera
        self.camera_offset = 0

        # Game state
        self.running = True
        self.background_color = BLACK
        self.bg_pulse = 0
        self.camera_shake = 0

    def create_insane_level(self):
        """Create the most insane level ever"""
        platforms = []

        # Ground (lava)
        platforms.append(Platform(0, WINDOW_HEIGHT - 50, WINDOW_WIDTH, "🔥"))

        # Starting platform
        platforms.append(Platform(50, 700, 400, "🟫"))

        # Floating platforms
        platform_emojis = ["🧱", "🪨", "🟩", "🟧", "🟪", "💎", "🧊", "🍕"]

        # Create chaotic platform layout
        for i in range(15):
            x = random.randint(100, WINDOW_WIDTH - 300)
            y = random.randint(200, 800)
            width = random.randint(150, 400)
            emoji = random.choice(platform_emojis)
            p = Platform(x, y, width, emoji)

            # Some platforms move!
            if random.random() > 0.6:
                p.moving = True
                p.move_range = random.randint(100, 300)
                p.move_speed = random.choice([-3, -2, 2, 3])

            platforms.append(p)

        # Deadly spikes
        for i in range(10):
            x = random.randint(200, WINDOW_WIDTH - 200)
            y = random.randint(300, 700)
            platforms.append(Platform(x, y, 100, "⚠️"))

        return platforms

    def spawn_power_ups(self):
        """Spawn crazy power-ups"""
        power_up_types = ["⚡", "🌟", "💊", "🍄", "🔮", "💣", "🎪", "🌈"]
        for i in range(8):
            x = random.randint(200, WINDOW_WIDTH - 200)
            y = random.randint(100, 600)
            power = random.choice(power_up_types)
            self.power_ups.append(PowerUp(x, y, power))

    def spawn_particles(self, x, y, count, emoji_list):
        """Spawn particle explosion"""
        for _ in range(count):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(2, 10)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed - 5
            emoji = random.choice(emoji_list)
            lifetime = random.randint(30, 60)
            rotation_speed = random.uniform(-10, 10)
            self.particles.append(Particle(x, y, vx, vy, emoji, lifetime, 0, rotation_speed))

    def spawn_new_platforms(self):
        """Spawn new platforms ahead of the camera for endless scrolling"""
        platform_emojis = ["🧱", "🪨", "🟩", "🟧", "🟪", "💎", "🧊", "🍕"]

        # Find rightmost platform
        max_x = max([p.x + p.width for p in self.platforms])

        # Spawn new platforms if we need more
        while max_x < self.camera_offset + WINDOW_WIDTH + 500:
            x = max_x + random.randint(100, 300)
            y = random.randint(300, 900)
            width = random.randint(150, 400)
            emoji = random.choice(platform_emojis)
            p = Platform(x, y, width, emoji)

            # Some platforms move
            if random.random() > 0.7:
                p.moving = True
                p.move_range = random.randint(100, 200)
                p.move_speed = random.choice([-2, 2, 3])

            self.platforms.append(p)

            # Spawn shit pickup on some platforms
            if random.random() > 0.6:
                shit_x = x + width / 2
                shit_y = y - 50
                self.shit_pickups.append(PowerUp(shit_x, shit_y, "💩"))

            max_x = x + width

    def update(self):
        """Update game state"""
        keys = pygame.key.get_pressed()

        # AUTO-SCROLL TO THE RIGHT! ENDLESS POOP JOURNEY!
        self.camera_offset += AUTO_SCROLL_SPEED
        self.spawn_new_platforms()

        # Clean up old platforms off screen
        self.platforms = [p for p in self.platforms if p.x > self.camera_offset - 500]

        # Update players
        for player in self.players:
            player.on_ground = False
            player.update(keys, self.joysticks, self.lasers, self.throwables)

            # Platform collision
            player_rect = pygame.Rect(player.x - 30, player.y - 30, 60, 60)

            for platform in self.platforms:
                plat_rect = platform.get_rect()

                if player_rect.colliderect(plat_rect):
                    # Landing on platform
                    if player.vy > 0 and player_rect.bottom > plat_rect.top and player_rect.bottom < plat_rect.top + 20:
                        player.y = plat_rect.top - 30
                        player.vy = 0
                        player.on_ground = True
                        player.double_jump_available = True

                        # Spawn landing particles
                        if random.random() > 0.7:
                            self.spawn_particles(player.x, player.y + 30, 5, ["💥", "✨", "💫", "⭐"])

                        # Danger platforms - INSTANT RESPAWN! ENDLESS LIVES!
                        if platform.emoji_type in ["🔥", "⚠️"]:
                            player.x = self.camera_offset + 200 + self.players.index(player) * 100
                            player.y = 300
                            player.vy = 0
                            self.spawn_particles(player.x, player.y, 20, ["💀", "☠️", "👻", "🔥"])
                            self.camera_shake = 10

            # Power-up collection
            for power_up in self.power_ups:
                if not power_up.collected and player_rect.colliderect(power_up.get_rect()):
                    power_up.collected = True
                    player.power_up = power_up.power_type
                    player.power_up_timer = 300
                    player.score += 100
                    self.spawn_particles(power_up.x, power_up.y, 15, ["✨", "⭐", "🌟", "💫"])
                    self.camera_shake = 5

            # SHIT PICKUP COLLECTION!
            for shit in self.shit_pickups:
                if not shit.collected and player_rect.colliderect(shit.get_rect()):
                    shit.collected = True
                    player.held_shit += 1
                    player.score += 20
                    self.spawn_particles(shit.x, shit.y, 10, ["💩", "✨", "🌟"])
                    self.camera_shake = 3

            # Keep players from falling too far behind camera
            if player.x < self.camera_offset - 100:
                player.x = self.camera_offset + 100
                player.vy = 0
            # Keep players from going too far ahead
            if player.x > self.camera_offset + WINDOW_WIDTH + 100:
                player.x = self.camera_offset + WINDOW_WIDTH - 100

        # Update platforms
        for platform in self.platforms:
            platform.update()

        # Update power-ups
        for power_up in self.power_ups:
            power_up.update()

        # Update shit pickups
        for shit in self.shit_pickups:
            shit.update()

        # Update SPACE LASERS!
        for laser in self.lasers[:]:
            laser.x += laser.vx
            laser.y += laser.vy
            laser.lifetime -= 1

            # Check laser hits players
            for player in self.players:
                if id(player) != laser.owner:  # Can't hit yourself
                    player_rect = pygame.Rect(player.x - 30, player.y - 30, 60, 60)
                    laser_rect = pygame.Rect(laser.x - 10, laser.y - 10, 20, 20)
                    if player_rect.colliderect(laser_rect):
                        # HIT! Respawn player
                        player.x = self.camera_offset + 200 + self.players.index(player) * 100
                        player.y = 300
                        player.vy = 0
                        self.spawn_particles(player.x, player.y, 30, ["💥", "⚡", "✨", "💫", "🔥"])
                        self.camera_shake = 15
                        # Give shooter points!
                        for p in self.players:
                            if id(p) == laser.owner:
                                p.score += 50
                        self.lasers.remove(laser)
                        break

            # Remove old or off-screen lasers
            if laser.lifetime <= 0 or laser.x < self.camera_offset - 100 or laser.x > self.camera_offset + WINDOW_WIDTH + 100:
                if laser in self.lasers:
                    self.lasers.remove(laser)

        # Update THROWABLE SHIT!
        for throwable in self.throwables[:]:
            throwable.x += throwable.vx
            throwable.y += throwable.vy
            throwable.vy += GRAVITY * 0.5  # Gravity on thrown shit
            throwable.rotation += throwable.vx * 2

            # Check throwable hits players
            for player in self.players:
                if id(player) != throwable.owner:  # Can't hit yourself
                    player_rect = pygame.Rect(player.x - 30, player.y - 30, 60, 60)
                    throw_rect = pygame.Rect(throwable.x - 20, throwable.y - 20, 40, 40)
                    if player_rect.colliderect(throw_rect):
                        # HIT! Respawn player
                        player.x = self.camera_offset + 200 + self.players.index(player) * 100
                        player.y = 300
                        player.vy = 0
                        self.spawn_particles(player.x, player.y, 25, ["💩", "💥", "✨", "🤮"])
                        self.camera_shake = 12
                        # Give thrower points!
                        for p in self.players:
                            if id(p) == throwable.owner:
                                p.score += 75  # More points for shit hits!
                        self.throwables.remove(throwable)
                        break

            # Check if throwable landed on platform (can be picked up again!)
            for platform in self.platforms:
                throw_rect = pygame.Rect(throwable.x - 20, throwable.y - 20, 40, 40)
                plat_rect = platform.get_rect()
                if throw_rect.colliderect(plat_rect) and throwable.vy > 0:
                    # Landed! Turn into pickup
                    if not throwable.on_ground:
                        throwable.on_ground = True
                        throwable.y = platform.y - 25
                        throwable.vx = 0
                        throwable.vy = 0
                        # Add as shit pickup!
                        self.shit_pickups.append(PowerUp(throwable.x, throwable.y, "💩"))
                        self.throwables.remove(throwable)
                        break

            # Remove off-screen throwables
            if throwable.y > WINDOW_HEIGHT + 100 or throwable.x < self.camera_offset - 200:
                if throwable in self.throwables:
                    self.throwables.remove(throwable)

        # Update particles
        for particle in self.particles[:]:
            particle.x += particle.vx
            particle.y += particle.vy
            particle.vy += 0.3  # Gravity on particles
            particle.rotation += particle.rotation_speed
            particle.lifetime -= 1
            if particle.lifetime <= 0:
                self.particles.remove(particle)

        # Background pulse
        self.bg_pulse += 0.05

        # Camera shake
        if self.camera_shake > 0:
            self.camera_shake -= 1

    def draw(self):
        """Draw everything"""
        # Psychedelic background
        r = int(abs(math.sin(self.bg_pulse * 0.5)) * 30)
        g = int(abs(math.sin(self.bg_pulse * 0.7)) * 30)
        b = int(abs(math.sin(self.bg_pulse * 0.3)) * 50)
        self.screen.fill((r, g, b))

        # Apply camera shake
        shake_x = random.randint(-self.camera_shake, self.camera_shake) if self.camera_shake > 0 else 0
        shake_y = random.randint(-self.camera_shake, self.camera_shake) if self.camera_shake > 0 else 0

        # Create surface for shake effect
        game_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        game_surface.fill((r, g, b))

        # Draw platforms (with camera offset)
        for platform in self.platforms:
            # Only draw if on screen
            if platform.x + platform.width > self.camera_offset and platform.x < self.camera_offset + WINDOW_WIDTH:
                # Temporarily adjust position for drawing
                original_x = platform.x
                platform.x = platform.x - self.camera_offset
                platform.draw(game_surface, self.platform_font)
                platform.x = original_x

        # Draw power-ups (with camera offset)
        for power_up in self.power_ups:
            if power_up.x > self.camera_offset and power_up.x < self.camera_offset + WINDOW_WIDTH:
                original_x = power_up.x
                power_up.x = power_up.x - self.camera_offset
                power_up.draw(game_surface, self.platform_font)
                power_up.x = original_x

        # Draw shit pickups (with camera offset)
        for shit in self.shit_pickups:
            if shit.x > self.camera_offset and shit.x < self.camera_offset + WINDOW_WIDTH:
                original_x = shit.x
                shit.x = shit.x - self.camera_offset
                shit.draw(game_surface, self.platform_font)
                shit.x = original_x

        # Draw SPACE LASERS! (with camera offset)
        laser_font = pygame.font.SysFont('Noto Color Emoji', 40)
        for laser in self.lasers:
            if laser.x > self.camera_offset and laser.x < self.camera_offset + WINDOW_WIDTH:
                screen_x = laser.x - self.camera_offset
                laser_surf = laser_font.render("⚡", True, (255, 255, 0))
                game_surface.blit(laser_surf, (int(screen_x) - 20, int(laser.y) - 20))

        # Draw THROWABLE SHIT! (with camera offset)
        shit_font = pygame.font.SysFont('Noto Color Emoji', 50)
        for throwable in self.throwables:
            if throwable.x > self.camera_offset and throwable.x < self.camera_offset + WINDOW_WIDTH:
                screen_x = throwable.x - self.camera_offset
                shit_surf = shit_font.render("💩", True, (139, 69, 19))
                rotated = pygame.transform.rotate(shit_surf, throwable.rotation)
                rect = rotated.get_rect(center=(int(screen_x), int(throwable.y)))
                game_surface.blit(rotated, rect)

        # Draw particles (with camera offset)
        for particle in self.particles:
            if particle.x > self.camera_offset and particle.x < self.camera_offset + WINDOW_WIDTH:
                screen_x = particle.x - self.camera_offset
                part_surf = self.particle_font.render(particle.emoji, True, (255, 255, 255))
                rotated = pygame.transform.rotate(part_surf, particle.rotation)
                alpha = int(255 * (particle.lifetime / 60))
                rotated.set_alpha(alpha)
                game_surface.blit(rotated, (int(screen_x), int(particle.y)))

        # Draw players (with camera offset)
        for player in self.players:
            # Temporarily adjust position for drawing
            original_x = player.x
            player.x = player.x - self.camera_offset
            # Also adjust trail positions
            original_trail = player.trail[:]
            player.trail = [(tx - self.camera_offset, ty, trot) for tx, ty, trot in player.trail]
            player.draw(game_surface, self.font, self.trail_font)
            player.x = original_x
            player.trail = original_trail

        # Draw UI
        for i, player in enumerate(self.players):
            score_text = self.ui_font.render(
                f"P{i+1} {player.emoji} Score: {player.score}",
                True, player.color
            )
            game_surface.blit(score_text, (10, 10 + i * 30))

        # Title
        title_text = self.ui_font.render("💩💩💩 CRAZYSHIETGAMEUNICODE42 💩💩💩", True, (255, 255, 0))
        game_surface.blit(title_text, (WINDOW_WIDTH // 2 - 300, 10))

        # Blit with shake
        self.screen.blit(game_surface, (shake_x, shake_y))

        pygame.display.flip()

    def run(self):
        """Main game loop"""
        print("🎮 GAME STARTING! PREPARE FOR MADNESS!")
        print("💩💩💩 ENDLESS AUTO-SCROLLING POOP BATTLE! 💩💩💩")
        print("")
        print("💩 Player 1 (ORANGE POOP): WASD + W=Jump / Space=Laser / E=Throw (or Controller 1)")
        print("💩 Player 2 (GREEN POOP): Arrows + Up=Jump (or Controller 2)")
        print("💩 Player 3 (BLUE POOP): IJKL + I=Jump (or Controller 3)")
        print("")
        print(f"🎮 {len(self.joysticks)} controller(s) detected!")
        print("")
        print("CONTROLLER CONTROLS:")
        print("  - Move: Analog Stick or D-Pad")
        print("  - Jump: A or B buttons")
        print("  - Shoot Laser: X button or RT/LT triggers ⚡")
        print("  - Throw Shit: Y button 💩")
        print("")
        print("FEATURES:")
        print("  ✓ ENDLESS LIVES - You respawn instantly!")
        print("  ✓ AUTO-SCROLLS to the right!")
        print("  ✓ Pick up 💩 to throw at enemies!")
        print("  ✓ Shoot ⚡ lasers at each other!")
        print("  ✓ Score points for hits!")
        print("")

        while self.running:
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    # Spawn random particles for fun
                    if event.key == pygame.K_SPACE:
                        x = random.randint(0, WINDOW_WIDTH)
                        y = random.randint(0, WINDOW_HEIGHT)
                        emojis = ["💥", "🎉", "🎊", "✨", "🌟", "💫", "🔥", "💀"]
                        self.spawn_particles(x, y, 30, emojis)

            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        print("🎮 GAME OVER! Thanks for the chaos!")


if __name__ == "__main__":
    game = CrazyGame()
    game.run()
