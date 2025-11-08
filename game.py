"""
Main Game Logic - CrazyGame class handles all game state and logic
"""

import pygame
import random
import math
from constants import *
from entities import Player, Platform, PowerUp, Particle, ThrowableShit
from sounds import SoundManager


class CrazyGame:
    """Main game class"""

    def __init__(self):
        # Initialize Pygame
        pygame.init()
        pygame.joystick.init()

        # Create window
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("💩💩💩 CRAZYSHIETGAMEUNICODE42 💩💩💩")
        self.clock = pygame.time.Clock()

        # Load fonts
        self.font = pygame.font.SysFont('Noto Color Emoji', EMOJI_SIZE)
        self.platform_font = pygame.font.SysFont('Noto Color Emoji', PLATFORM_EMOJI_SIZE)
        self.particle_font = pygame.font.SysFont('Noto Color Emoji', PARTICLE_SIZE)
        self.trail_font = pygame.font.SysFont('Noto Color Emoji', 60)
        self.ui_font = pygame.font.SysFont('monospace', 24, bold=True)
        self.shit_font = pygame.font.SysFont('Noto Color Emoji', 50)

        # Initialize sound manager
        self.sound_manager = SoundManager()

        # Initialize controllers
        self.joysticks = []
        for i in range(pygame.joystick.get_count()):
            joy = pygame.joystick.Joystick(i)
            joy.init()
            self.joysticks.append(joy)
            print(f"🎮 Controller {i} connected: {joy.get_name()}")

        # Create players
        self.players = self._create_players()

        # Create initial level
        self.platforms = self._create_initial_level()
        self.power_ups = []
        self.shit_pickups = []

        # Game objects
        self.particles = []
        self.throwables = []

        # Camera
        self.camera_offset = 0

        # Game state
        self.running = True
        self.bg_pulse = 0
        self.camera_shake = 0

    def _create_players(self):
        """Create the three poop players"""
        players = [
            Player(200, 500, "💩", ORANGE_POOP, {
                'type': 'controller' if len(self.joysticks) > 0 else 'keyboard',
                'controller_id': 0,
                'left': pygame.K_a,
                'right': pygame.K_d,
                'jump': pygame.K_w,
                'throw': pygame.K_SPACE
            }, player_id=0),
            Player(400, 500, "💩", GREEN_POOP, {
                'type': 'controller' if len(self.joysticks) > 1 else 'keyboard',
                'controller_id': 1,
                'left': pygame.K_LEFT,
                'right': pygame.K_RIGHT,
                'jump': pygame.K_UP,
                'throw': pygame.K_RSHIFT
            }, player_id=1),
            Player(600, 500, "💩", BLUE_POOP, {
                'type': 'controller' if len(self.joysticks) > 2 else 'keyboard',
                'controller_id': 2,
                'left': pygame.K_j,
                'right': pygame.K_l,
                'jump': pygame.K_i,
                'throw': pygame.K_u
            }, player_id=2)
        ]
        return players

    def _create_initial_level(self):
        """Create starting platforms"""
        platforms = []

        # Starting platform (big and safe)
        platforms.append(Platform(50, 700, 600, "🟫"))

        # More starting platforms
        for i in range(10):
            x = 700 + i * random.randint(150, 350)
            y = random.randint(400, 850)
            width = random.randint(150, 400)
            emoji = random.choice(PLATFORM_EMOJIS)
            p = Platform(x, y, width, emoji)

            # Some move
            if random.random() > 0.7:
                p.moving = True
                p.move_range = random.randint(100, 200)
                p.move_speed = random.choice([-2, 2])

            platforms.append(p)

        return platforms

    def _spawn_new_platforms(self):
        """Spawn new platforms ahead of camera"""
        if not self.platforms:
            max_x = self.camera_offset
        else:
            max_x = max([p.x + p.width for p in self.platforms])

        # Spawn platforms if needed
        while max_x < self.camera_offset + WINDOW_WIDTH + 800:
            x = max_x + random.randint(100, 300)
            y = random.randint(400, 900)
            width = random.randint(150, 400)
            emoji = random.choice(PLATFORM_EMOJIS)
            p = Platform(x, y, width, emoji)

            if random.random() > 0.75:
                p.moving = True
                p.move_range = random.randint(100, 200)
                p.move_speed = random.choice([-2, 2])

            self.platforms.append(p)

            # Spawn shit pickup on some platforms
            if random.random() > 0.5:
                shit_x = x + width / 2
                shit_y = y - 50
                self.shit_pickups.append(PowerUp(shit_x, shit_y, "💩"))

            max_x = x + width

    def _respawn_player(self, player):
        """Respawn player in visible area"""
        # Respawn in the center-left of the screen
        player.x = self.camera_offset + 300
        player.y = 300
        player.vx = 0
        player.vy = 0
        self._spawn_particles(player.x, player.y, 20, ["💀", "☠️", "👻", "🔥"])
        self.camera_shake = 10
        # Death sound!
        self.sound_manager.player_died()

    def _spawn_particles(self, x, y, count, emoji_list):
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

    def update(self):
        """Update all game logic"""
        keys = pygame.key.get_pressed()

        # AUTO-SCROLL (SLOW!)
        self.camera_offset += AUTO_SCROLL_SPEED
        self._spawn_new_platforms()

        # Clean up old platforms
        self.platforms = [p for p in self.platforms if p.x + p.width > self.camera_offset - 500]

        # Update players
        for player in self.players:
            player.on_ground = False
            player.update(keys, self.joysticks, self.throwables, self.sound_manager)

            # Platform collision
            player_rect = player.get_rect()

            for platform in self.platforms:
                plat_rect = platform.get_rect()

                if player_rect.colliderect(plat_rect):
                    # Landing on platform
                    if player.vy > 0 and player_rect.bottom > plat_rect.top and player_rect.bottom < plat_rect.top + 20:
                        player.y = plat_rect.top - 30
                        player.vy = 0
                        player.on_ground = True
                        player.double_jump_available = True

                        if random.random() > 0.8:
                            self._spawn_particles(player.x, player.y + 30, 5, ["💥", "✨", "💫"])

                        # Deadly platforms
                        if platform.emoji_type in ["🔥", "⚠️"]:
                            self._respawn_player(player)

            # Shit pickup collection
            for shit in self.shit_pickups:
                if not shit.collected and player_rect.colliderect(shit.get_rect()):
                    shit.collected = True
                    player.held_shit += 1
                    player.score += 20
                    self._spawn_particles(shit.x, shit.y, 10, ["💩", "✨"])
                    # SOUND EFFECT!
                    self.sound_manager.poop_collected()

            # PLAYER ON PLAYER COLLISION - STEAL POOP!
            for other_player in self.players:
                if other_player.player_id != player.player_id:
                    other_rect = other_player.get_rect()
                    if player_rect.colliderect(other_rect):
                        # Check if player is above other player (jumping on them)
                        if player.vy > 0 and player.y < other_player.y:
                            # STEAL POOP!
                            if other_player.held_shit > 0:
                                stolen = min(other_player.held_shit, 2)  # Steal up to 2 poops
                                other_player.held_shit -= stolen
                                player.held_shit += stolen
                                player.score += 50

                                # Bounce player up!
                                player.vy = JUMP_POWER * 0.6
                                player.double_jump_available = True

                                # Sound and particles!
                                self.sound_manager.poop_stolen()
                                self._spawn_particles(other_player.x, other_player.y, 15, ["💩", "✨", "💀", "😱"])
                                self.camera_shake = 8

            # KEEP PLAYERS IN VIEW!
            # If player falls too far behind camera
            if player.x < self.camera_offset - 100:
                self._respawn_player(player)

            # If player goes too far ahead
            if player.x > self.camera_offset + WINDOW_WIDTH - 100:
                player.x = self.camera_offset + WINDOW_WIDTH - 100

            # If player falls off bottom
            if player.y > WINDOW_HEIGHT + 50:
                self._respawn_player(player)

        # Update platforms
        for platform in self.platforms:
            platform.update()

        # Update shit pickups
        for shit in self.shit_pickups:
            shit.update()

        # Update THROWABLE SHIT
        for throwable in self.throwables[:]:
            throwable.x += throwable.vx
            throwable.y += throwable.vy
            throwable.vy += GRAVITY * 0.5
            throwable.rotation += throwable.vx * 2

            # Check hits on players
            for player in self.players:
                if player.player_id != throwable.owner_id:
                    player_rect = player.get_rect()
                    throw_rect = pygame.Rect(throwable.x - 20, throwable.y - 20, 40, 40)
                    if player_rect.colliderect(throw_rect):
                        # HIT!
                        self._respawn_player(player)
                        self._spawn_particles(player.x, player.y, 25, ["💩", "💥", "✨", "🤮"])
                        self.camera_shake = 12

                        # Give thrower points
                        for p in self.players:
                            if p.player_id == throwable.owner_id:
                                p.score += 100

                        # HIT SOUND!
                        self.sound_manager.hit_enemy()

                        if throwable in self.throwables:
                            self.throwables.remove(throwable)
                        break

            # Check if landed on platform
            if throwable in self.throwables:
                for platform in self.platforms:
                    throw_rect = pygame.Rect(throwable.x - 20, throwable.y - 20, 40, 40)
                    plat_rect = platform.get_rect()
                    if throw_rect.colliderect(plat_rect) and throwable.vy > 0:
                        if not throwable.on_ground:
                            throwable.on_ground = True
                            # Turn into pickup
                            self.shit_pickups.append(PowerUp(throwable.x, throwable.y - 25, "💩"))
                            self.throwables.remove(throwable)
                            break

            # Remove off-screen throwables
            if throwable in self.throwables:
                if throwable.y > WINDOW_HEIGHT + 100 or throwable.x < self.camera_offset - 300:
                    self.throwables.remove(throwable)

        # Update particles
        for particle in self.particles[:]:
            particle.x += particle.vx
            particle.y += particle.vy
            particle.vy += 0.3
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

        # Camera shake
        shake_x = random.randint(-self.camera_shake, self.camera_shake) if self.camera_shake > 0 else 0
        shake_y = random.randint(-self.camera_shake, self.camera_shake) if self.camera_shake > 0 else 0

        # Game surface
        game_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        game_surface.fill((r, g, b))

        # Draw platforms
        for platform in self.platforms:
            if platform.x + platform.width > self.camera_offset and platform.x < self.camera_offset + WINDOW_WIDTH:
                platform.draw(game_surface, self.platform_font, self.camera_offset)

        # Draw shit pickups
        for shit in self.shit_pickups:
            if shit.x > self.camera_offset and shit.x < self.camera_offset + WINDOW_WIDTH:
                shit.draw(game_surface, self.platform_font, self.camera_offset)

        # Draw throwable shit
        for throwable in self.throwables:
            if throwable.x > self.camera_offset and throwable.x < self.camera_offset + WINDOW_WIDTH:
                screen_x = throwable.x - self.camera_offset
                shit_surf = self.shit_font.render("💩", True, (139, 69, 19))
                rotated = pygame.transform.rotate(shit_surf, throwable.rotation)
                rect = rotated.get_rect(center=(int(screen_x), int(throwable.y)))
                game_surface.blit(rotated, rect)

        # Draw particles
        for particle in self.particles:
            if particle.x > self.camera_offset and particle.x < self.camera_offset + WINDOW_WIDTH:
                screen_x = particle.x - self.camera_offset
                part_surf = self.particle_font.render(particle.emoji, True, (255, 255, 255))
                rotated = pygame.transform.rotate(part_surf, particle.rotation)
                alpha = int(255 * (particle.lifetime / 60))
                rotated.set_alpha(alpha)
                game_surface.blit(rotated, (int(screen_x), int(particle.y)))

        # Draw players
        for player in self.players:
            player.draw(game_surface, self.font, self.trail_font, self.camera_offset)

        # Draw UI
        for i, player in enumerate(self.players):
            score_text = self.ui_font.render(
                f"P{i+1} {player.emoji} Score: {player.score} Shit: {player.held_shit}",
                True, player.color
            )
            game_surface.blit(score_text, (10, 10 + i * 30))

        # Title
        title_text = self.ui_font.render("💩💩💩 ENDLESS POOP BATTLE 💩💩💩", True, (255, 255, 0))
        game_surface.blit(title_text, (WINDOW_WIDTH // 2 - 250, 10))

        # Blit with shake
        self.screen.blit(game_surface, (shake_x, shake_y))
        pygame.display.flip()

    def run(self):
        """Main game loop"""
        print("🎮 GAME STARTING!")
        print("💩💩💩 ENDLESS AUTO-SCROLLING POOP BATTLE! 💩💩💩")
        print("")
        print("CONTROLS:")
        print("  P1 (ORANGE 💩): WASD move, W jump, SPACE throw")
        print("  P2 (GREEN 💩): Arrows move, UP jump, RSHIFT throw")
        print("  P3 (BLUE 💩): IJKL move, I jump, U throw")
        print("")
        print("CONTROLLER: Stick/D-Pad move, A/B jump, X/Y throw")
        print("")
        print(f"🎮 {len(self.joysticks)} controller(s) detected!")
        print("")
        print("✓ THROW SHIT at enemies!")
        print("✓ DOUBLE JUMP (jump in air)")
        print("✓ JUMP ON PLAYERS to steal their poop!")
        print("✓ SOUND EFFECTS with espeak!")
        print("✓ SLOW scroll - Stay in view!")
        print("✓ ENDLESS lives!")
        print("")

        # Game start sound
        self.sound_manager.game_start()

        while self.running:
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False

            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        print("🎮 Thanks for playing!")
