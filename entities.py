"""
Game Entities - All game objects (Player, Platform, Particle, etc)
"""

import pygame
import math
from dataclasses import dataclass
from constants import *


@dataclass
class Particle:
    """Particle effects"""
    x: float
    y: float
    vx: float
    vy: float
    emoji: str
    lifetime: int
    rotation: float = 0
    rotation_speed: float = 0


@dataclass
class ThrowableShit:
    """Throwable shit projectiles"""
    x: float
    y: float
    vx: float
    vy: float
    owner_id: int  # Which player threw it
    rotation: float = 0
    on_ground: bool = False


class Player:
    """Poop emoji player character"""

    def __init__(self, x, y, emoji, color, controls, player_id):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.emoji = emoji
        self.color = color
        self.controls = controls
        self.player_id = player_id

        # State
        self.on_ground = False
        self.jumping = False
        self.double_jump_available = True

        # Visual
        self.squish = 1.0
        self.rotation = 0
        self.trail = []

        # Gameplay
        self.score = 0
        self.held_shit = 3  # Start with 3 throwable shits!
        self.throw_cooldown = 0
        self.throw_pressed = False

    def update(self, keys, joysticks, throwables, sound_manager=None):
        """Update player physics and movement"""
        # Handle input
        move_x = 0
        jump_pressed = False
        throw_pressed_now = False
        did_double_jump = False

        # Keyboard controls
        if self.controls['type'] == 'keyboard':
            if keys[self.controls['left']]:
                move_x -= 1
            if keys[self.controls['right']]:
                move_x += 1
            if keys[self.controls['jump']]:
                jump_pressed = True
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

                # Throw shit (X or Y buttons - 2,3)
                if num_buttons > 2 and joy.get_button(2):
                    throw_pressed_now = True
                if num_buttons > 3 and joy.get_button(3):
                    throw_pressed_now = True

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
                did_double_jump = True
                # Visual feedback for double jump!
                self.rotation += 360  # Spin!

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

        # Cooldown timer
        if self.throw_cooldown > 0:
            self.throw_cooldown -= 1

        # THROW SHIT!
        if throw_pressed_now and not self.throw_pressed and self.throw_cooldown == 0 and self.held_shit > 0:
            throw_speed_x = 12
            throw_speed_y = -8
            direction = 1 if move_x >= 0 else -1
            if move_x == 0:
                direction = 1
            throwables.append(ThrowableShit(
                self.x, self.y,
                throw_speed_x * direction, throw_speed_y,
                self.player_id
            ))
            self.held_shit -= 1
            self.throw_cooldown = 30
            self.score += 10

            # Sound effect!
            if sound_manager:
                sound_manager.shit_thrown()

        self.throw_pressed = throw_pressed_now

        # Double jump sound effect
        if did_double_jump and sound_manager:
            sound_manager.double_jump()

    def draw(self, screen, font, trail_font, camera_offset):
        """Draw the player with camera offset applied"""
        screen_x = self.x - camera_offset

        # Draw trail
        for i, (tx, ty, trot) in enumerate(self.trail):
            trail_screen_x = tx - camera_offset
            alpha = int(255 * (i / len(self.trail)) * 0.3)
            trail_surf = trail_font.render(self.emoji, True, self.color)
            trail_surf.set_alpha(alpha)
            rect = trail_surf.get_rect(center=(int(trail_screen_x), int(ty)))
            screen.blit(trail_surf, rect)

        # Draw main character with squash and stretch
        emoji_surf = font.render(self.emoji, True, self.color)
        width = int(EMOJI_SIZE * self.squish)
        height = int(EMOJI_SIZE / self.squish)
        scaled = pygame.transform.scale(emoji_surf, (width, height))
        rotated = pygame.transform.rotate(scaled, self.rotation)
        rect = rotated.get_rect(center=(int(screen_x), int(self.y)))
        screen.blit(rotated, rect)

        # Shit counter
        if self.held_shit > 0:
            shit_font = pygame.font.SysFont('Noto Color Emoji', 25)
            shit_text = "💩" * min(self.held_shit, 5)
            shit_surf = shit_font.render(shit_text, True, (255, 255, 255))
            screen.blit(shit_surf, (screen_x - 30, self.y + 40))

    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x - 30, self.y - 30, 60, 60)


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

    def update(self):
        """Update platform position if moving"""
        if self.moving:
            self.x += self.move_speed
            if abs(self.x - self.original_x) > self.move_range:
                self.move_speed *= -1

    def draw(self, screen, font, camera_offset):
        """Draw platform as a row of emojis with camera offset"""
        screen_x = self.x - camera_offset
        emoji_count = int(self.width / PLATFORM_EMOJI_SIZE)
        for i in range(emoji_count):
            emoji_surf = font.render(self.emoji_type, True, (255, 255, 255))
            screen.blit(emoji_surf, (screen_x + i * PLATFORM_EMOJI_SIZE, self.y))

    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x, self.y, self.width, self.height)


class PowerUp:
    """Power-up collectible"""

    def __init__(self, x, y, power_type):
        self.x = x
        self.y = y
        self.power_type = power_type
        self.emoji = power_type
        self.bobble = 0
        self.collected = False

    def update(self):
        """Bobbing animation"""
        self.bobble += 0.1

    def draw(self, screen, font, camera_offset):
        """Draw power-up with bobbing animation and camera offset"""
        if not self.collected:
            screen_x = self.x - camera_offset
            y_offset = math.sin(self.bobble) * 10
            emoji_surf = font.render(self.emoji, True, (255, 255, 255))
            screen.blit(emoji_surf, (screen_x, self.y + y_offset))

    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x, self.y, 50, 50)
