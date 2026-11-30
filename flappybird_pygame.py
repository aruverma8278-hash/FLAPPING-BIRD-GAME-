
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Game")

# Colors
WHITE = (255, 255, 255)
BLUE = (100, 180, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 220, 0)

# Clock and font
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# Bird settings
bird_x = 80
bird_y = 250
bird_size = 30
bird_velocity = 0
gravity = 0.5
jump = -8

# Pipe settings
pipe_width = 60
pipe_gap = 160
pipe_x = WIDTH
pipe_height = random.randint(150, 350)
pipe_speed = 3

# Score
score = 0

# Game status
game_over = False

# Main game loop
while True:

    # Close game window
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Bird jumps
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bird_velocity = jump

            # Restart game
            if event.key == pygame.K_r and game_over:
                bird_y = 250
                bird_velocity = 0
                pipe_x = WIDTH
                pipe_height = random.randint(150, 350)
                score = 0
                game_over = False

    if not game_over:

        # Apply gravity
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move pipe
        pipe_x -= pipe_speed

        # Generate new pipe
        if pipe_x < -pipe_width:
            pipe_x = WIDTH
            pipe_height = random.randint(150, 350)
            score += 1

        # Bird rectangle
        bird = pygame.Rect(
            bird_x, int(bird_y), bird_size, bird_size
        )

        # Pipe rectangles
        top_pipe = pygame.Rect(
            pipe_x, 0, pipe_width, pipe_height
        )

        bottom_pipe = pygame.Rect(
            pipe_x,
            pipe_height + pipe_gap,
            pipe_width,
            HEIGHT
        )

        # Collision detection
        if bird.colliderect(top_pipe) or bird.colliderect(bottom_pipe):
            game_over = True

        # Check screen boundaries
        if bird_y < 0 or bird_y + bird_size > HEIGHT:
            game_over = True

    # Draw background
    screen.fill(BLUE)

    # Draw bird
    pygame.draw.ellipse(
        screen, YELLOW,
        (bird_x, int(bird_y), bird_size, bird_size)
    )

    # Draw pipes
    pygame.draw.rect(
        screen, GREEN,
        (pipe_x, 0, pipe_width, pipe_height)
    )

    pygame.draw.rect(
        screen, GREEN,
        (pipe_x, pipe_height + pipe_gap,
         pipe_width, HEIGHT)
    )

    # Display score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    # Game over screen
    if game_over:

        over_text = font.render(
            "GAME OVER", True, BLACK
        )

        restart_text = font.render(
            "Press R to Restart", True, BLACK
        )

        screen.blit(over_text, (100, 250))
        screen.blit(restart_text, (65, 300))

    # Update display
    pygame.display.update()

    # Game speed
    clock.tick(60)