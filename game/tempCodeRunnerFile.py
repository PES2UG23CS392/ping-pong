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
        if self.ball.rect().colliderect(self.player.rect()):
            # Ball hit player paddle
            self.ball.x = self.player.x + self.player.width  # prevent sticking inside paddle
            self.ball.velocity_x *= -1
        elif self.ball.rect().colliderect(self.ai.rect()):
            # Ball hit AI paddle
            self.ball.x = self.ai.x - self.ball.width  # prevent sticking inside paddle
            self.ball.velocity_x *= -1

        # Check scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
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
        winner_text = ""
        if self.player_score >= self.target_score:
            winner_text = "Player Wins!"
        elif self.ai_score >= self.target_score:
            winner_text = "AI Wins!"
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

        return True  # Game over
    def show_replay_menu(self, screen):
        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("Arial", 40)
        instructions = [
            "Select Game Mode:",
            "Press 3 - Best of 3",
            "Press 5 - Best of 5",
            "Press 7 - Best of 7",
            "Press ESC - Exit"
        ]

        # Display instructions
        for i, line in enumerate(instructions):
            text_surface = font.render(line, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.width // 2, 150 + i * 60))
            screen.blit(text_surface, text_rect)

        pygame.display.flip()

        # Wait for valid key input
        waiting = True
        new_target = None
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        new_target = 2  # Best of 3 → first to 2 wins
                    elif event.key == pygame.K_5:
                        new_target = 3  # Best of 5 → first to 3 wins
                    elif event.key == pygame.K_7:
                        new_target = 4  # Best of 7 → first to 4 wins
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()

                    if new_target is not None:
                        waiting = False

        # Reset game state
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        return new_target
