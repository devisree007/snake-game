import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Snake settings
snake_size = 10
snake_speed = 15
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 35)

def show_text(msg, color, x, y):
    text = font.render(msg, True, color)
    screen.blit(text, (x, y))

def game_loop():
    game_over = False
    game_close = False

    # Snake starting position
    x1 = WIDTH // 2
    y1 = HEIGHT // 2

    x1_change = 0
    y1_change = 0

    snake_list = []
    snake_length = 1

    # Food position
    food_x = round(random.randrange(0, WIDTH - snake_size) / 10.0) * 10
    food_y = round(random.randrange(0, HEIGHT - snake_size) / 10.0) * 10

    while not game_over:

        while game_close:
            screen.fill(BLACK)
            show_text("Game Over! Press C-Play Again or Q-Quit", RED, 70, 150)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        # Key events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -snake_size
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_size
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -snake_size
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = snake_size
                    x1_change = 0

        # Move snake
        x1 += x1_change
        y1 += y1_change

        # Game boundary check
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True

        screen.fill(BLACK)

        # Draw food
        # pygame.draw.rect(screen, GREEN, [food_x, food_y, snake_size, snake_size])
        pygame.draw.circle(screen, GREEN, (food_x + snake_size//2, food_y + snake_size//2), snake_size//2)

        # Snake movement
        snake_head = []
        snake_head.append(x1)
        snake_head.append(y1)
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        # Snake collision with itself
        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        # Draw snake
        for x in snake_list:
            #pygame.draw.rect(screen, WHITE, [x[0], x[1], snake_size, snake_size])
            pygame.draw.circle(screen, WHITE, (x[0] + snake_size//2, x[1] + snake_size//2), snake_size//2)

        pygame.display.update()

        # Food collision
        if x1 == food_x and y1 == food_y:
            food_x = round(random.randrange(0, WIDTH - snake_size) / 10.0) * 10
            food_y = round(random.randrange(0, HEIGHT - snake_size) / 10.0) * 10
            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    sys.exit()


game_loop()