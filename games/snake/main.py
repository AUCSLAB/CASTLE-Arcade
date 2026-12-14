
import pygame
import random

pygame.init()

# display configuration
display = min(2, pygame.display.get_num_displays() - 1)

screen = pygame.display.set_mode(
    (0, 0), pygame.FULLSCREEN, display=display
)

pygame.display.set_caption("CASTLE Arcade - Snake")
pygame.mouse.set_visible(False)

width, height = screen.get_size()

# colors
BACKGROUND = (15, 20, 30)
GREEN = (70, 220, 120)
RED = (240, 70, 70)
GOLD = (255, 210, 60)
WHITE = (245, 245, 245)
GRID = (25, 32, 45)

# game board
CELL = max(15, min(width, height) // 24)
COLS = width // CELL
ROWS = (height - 160) // CELL

OFFSET_X = (width - COLS * CELL) // 2
OFFSET_Y = 100

font = pygame.font.Font(None, max(24, width // 20))
large_font = pygame.font.Font(None, max(40, width // 10))

clock = pygame.time.Clock()


def create_food(snake):
    available = [
        (x, y)
        for x in range(COLS)
        for y in range(ROWS)
        if (x, y) not in snake
    ]

    return random.choice(available) if available else None


def reset_game():
    x = COLS // 2
    y = ROWS // 2

    snake = [(x, y), (x - 1, y), (x - 2, y)]

    return snake, (1, 0), create_food(snake), 0


def draw_text(text, font, color, y):
    image = font.render(text, True, color)

    screen.blit(
        image,
        image.get_rect(center=(width // 2, y))
    )


def draw_cell(position, color):
    x, y = position

    rect = pygame.Rect(
        OFFSET_X + x * CELL,
        OFFSET_Y + y * CELL,
        CELL - 2,
        CELL - 2
    )

    pygame.draw.rect(screen, color, rect, border_radius=3)


snake, direction, food, score = reset_game()
next_direction = direction

running = True
started = False
game_over = False
won = False

last_move = pygame.time.get_ticks()

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key in (
                pygame.K_SPACE,
                pygame.K_RETURN,
                pygame.K_1
            ):
                if game_over:
                    snake, direction, food, score = reset_game()
                    next_direction = direction
                    game_over = False
                    won = False

                if not started:
                    last_move = pygame.time.get_ticks()

                started = True

            elif event.key in (pygame.K_w, pygame.K_UP):
                if direction != (0, 1):
                    next_direction = (0, -1)

            elif event.key in (pygame.K_s, pygame.K_DOWN):
                if direction != (0, -1):
                    next_direction = (0, 1)

            elif event.key in (pygame.K_a, pygame.K_LEFT):
                if direction != (1, 0):
                    next_direction = (-1, 0)

            elif event.key in (pygame.K_d, pygame.K_RIGHT):
                if direction != (-1, 0):
                    next_direction = (1, 0)

    now = pygame.time.get_ticks()
    speed = max(65, 150 - score * 3)

    if started and not game_over and now - last_move >= speed:

        last_move = now
        direction = next_direction

        head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        eating = head == food
        body = snake if eating else snake[:-1]

        if (
            head[0] < 0 or head[0] >= COLS
            or head[1] < 0 or head[1] >= ROWS
            or head in body
        ):
            game_over = True

        else:
            snake.insert(0, head)

            if eating:
                score += 1
                food = create_food(snake)

                if food is None:
                    won = True
                    game_over = True
            else:
                snake.pop()

    screen.fill(BACKGROUND)

    draw_text("SNAKE", large_font, GOLD, 30)
    draw_text(f"Score: {score}", font, WHITE, 75)

    # draw the game grid
    for x in range(COLS):
        for y in range(ROWS):
            draw_cell((x, y), GRID)

    for segment in snake:
        draw_cell(segment, GREEN)

    if food is not None:
        draw_cell(food, RED)

    if not started:
        draw_text(
            "PRESS START",
            large_font, GOLD, height // 2
        )

    elif game_over:
        draw_text(
            "YOU WIN!" if won else "GAME OVER",
            large_font, GOLD, height // 2
        )

        draw_text(
            "Press START to retry",
            font, WHITE, height // 2 + 50
        )

    draw_text(
        "WASD: Move  |  ESC: Exit",
        font, WHITE, height - 25
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
