import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # --- Task 4: Load Sounds ---
        try:
            # NOTE: Place your .wav files in an 'assets' folder relative to main.py
            self.paddle_hit_sound = pygame.mixer.Sound('assets/paddle_hit.wav')
            self.wall_bounce_sound = pygame.mixer.Sound('assets/wall_bounce.wav')
            self.score_sound = pygame.mixer.Sound('assets/score.wav')
        except (pygame.error, FileNotFoundError) as e:
            print(f"Error loading sound files. Ensure 'assets/paddle_hit.wav', etc., exist. Error: {e}")
            self.paddle_hit_sound = None
            self.wall_bounce_sound = None
            self.score_sound = None


    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        # 1. Wall Bounce (Plays sound if move returns True)
        wall_hit = self.ball.move()
        if wall_hit and self.wall_bounce_sound:
            self.wall_bounce_sound.play()
            
        # 2. Paddle Hit (Plays sound if check_collision returns True)
        paddle_hit = self.ball.check_collision(self.player, self.ai) 
        if paddle_hit and self.paddle_hit_sound:
            self.paddle_hit_sound.play()

        # 3. Scoring (Plays sound and resets ball)
        scored = False
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
            scored = True
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()
            scored = True
            
        if scored and self.score_sound:
            self.score_sound.play()

        self.ai.auto_track(self.ball, self.height)
        
    def reset_game(self):
        """Resets scores and the ball position for a new game (Task 3)."""
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))