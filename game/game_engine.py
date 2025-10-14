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

        self.sound_paddle = pygame.mixer.Sound("sounds/paddle_hit.mp3")
        self.sound_wall = pygame.mixer.Sound("sounds/wall_bounce.mp3")
        self.sound_score = pygame.mixer.Sound("sounds/score.mp3")

        self.ball.sound_wall = self.sound_wall
        self.ball.sound_paddle = self.sound_paddle
        self.ball.sound_score = self.sound_score


    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
    # Move the ball first
        self.ball.move()

        # Paddle collision check
        # Paddle collision check
        if self.ball.rect().colliderect(self.player.rect()):
            self.ball.x = self.player.x + self.player.width
            self.ball.velocity_x *= -1
            if hasattr(self.ball, "sound_paddle"):
                self.ball.sound_paddle.play(maxtime=250)

        elif self.ball.rect().colliderect(self.ai.rect()):
            self.ball.x = self.ai.x - self.ball.width
            self.ball.velocity_x *= -1
            if hasattr(self.ball, "sound_paddle"):
                self.ball.sound_paddle.play(maxtime=250)

        # Check scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            if hasattr(self.ball, "sound_score"):
                self.ball.sound_score.play(maxtime=100)
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            if hasattr(self.ball, "sound_score"):
                self.ball.sound_score.play(maxtime=100)
            self.ball.reset()

        # AI movement
        self.ai.auto_track(self.ball, self.height)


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

    def check_game_over(self, screen):
        """Check if game is over. Display winner on screen and return winner name."""
        winner_text = ""
        winner_name = None
        if self.player_score >= self.target_score:
            winner_text = "Player Wins!"
            winner_name = "Player"
        elif self.ai_score >= self.target_score:
            winner_text = "AI Wins!"
            winner_name = "AI"
        else:
            return None  # No winner yet

        # Fill screen and show winner
        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("Arial", 50)
        text_surface = font.render(winner_text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2))
        screen.blit(text_surface, text_rect)
        pygame.display.flip()

        # Keep message on screen for 3 seconds
        pygame.time.delay(3000)
        return winner_name
        return True  # Game over
    
    def show_menu(self, screen):
        selecting = True
        while selecting:
            screen.fill((0, 0, 0))
            font = pygame.font.SysFont("Arial", 40)
            title = font.render("Menu", True, (255, 255, 255))
            text1 = font.render("Press 3 for Best of 3", True, (255, 255, 255))
            text2 = font.render("Press 5 for Best of 5", True, (255, 255, 255))
            text3 = font.render("Press 7 for Best of 7", True, (255, 255, 255))
            text4 = font.render("Press ESC to Exit", True, (255, 255, 255))

            screen.blit(title, (self.width // 2 - 70, self.height // 2 - 150))
            screen.blit(text1, (self.width // 2 - 150, self.height // 2 - 50))
            screen.blit(text2, (self.width // 2 - 150, self.height // 2))
            screen.blit(text3, (self.width // 2 - 150, self.height // 2 + 50))
            screen.blit(text4, (self.width // 2 - 150, self.height // 2 + 100))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        return 3
                    elif event.key == pygame.K_5:
                        return 5
                    elif event.key == pygame.K_7:
                        return 7
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()