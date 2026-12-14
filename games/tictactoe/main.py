
import pygame
import sys
import random

# Scoreboard (move to top so it's always in scope)
score = {'X': 0, 'O': 0, 'Tie': 0}

# Initialize Pygame
pygame.init()

# Initialize Pygame mixer
pygame.mixer.init()

# Load sound file
hit = pygame.mixer.Sound('sound_files/hit.wav')
end = pygame.mixer.Sound('sound_files/end.wav')

# Set the dimensions of the window
width = 300
height = 400  # Increased height to accommodate scoreboard and buttons
size = (width, height)

# Set the colors
black = (30, 30, 30)
white = (245, 245, 245)
gray = (200, 200, 200)
blue = (70, 130, 180)
hover_color = (220, 220, 255)
gold = (255, 215, 0)

# Set the font
font = pygame.font.SysFont('Arial', 100)
title_font = pygame.font.SysFont('Arial', 20, bold=True)
instruction_font = pygame.font.SysFont('Arial', 14)
score_font = pygame.font.SysFont('Arial', 16)

# Set the screen
screen = pygame.display.set_mode(size, pygame.FULLSCREEN | pygame.SCALED, display=min(2, pygame.display.get_num_displays() - 1))
pygame.display.set_caption('Tic Tac Toe')

# Set the board
def create_board():
    """Create a new empty board."""
    return [['', '', ''], ['', '', ''], ['', '', '']]

board = create_board()

# Draw game mode selection menu

def select_game_mode():
    clock = pygame.time.Clock()
    selected = 1

    while True:
        screen.fill(white)

        title = title_font.render("Select Game Mode", True, black)
        screen.blit(title, (50, 40))

        options = [
            "1. Human vs Human",
            "2. Human vs Computer"
        ]

        for i, option in enumerate(options):
            rect = pygame.Rect(30, 100 + i * 70, 240, 50)

            color = hover_color if selected == i + 1 else gray
            pygame.draw.rect(screen, color, rect, border_radius=10)

            text = instruction_font.render(option, True, black)
            screen.blit(text, text.get_rect(center=rect.center))

        text = instruction_font.render(
            "Joystick + FIRE to select", True, black
        )
        screen.blit(text, (65, 270))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    sys.exit()

                if event.key == pygame.K_1:
                    return 1

                if event.key == pygame.K_2:
                    return 2

                if event.key in (
                    pygame.K_w, pygame.K_s,
                    pygame.K_UP, pygame.K_DOWN
                ):
                    selected = 3 - selected

                if event.key in (
                    pygame.K_SPACE, pygame.K_RETURN
                ):
                    return selected

        clock.tick(60)


def computer_move():
    def minimax(board, depth, is_maximizing):
        winner = check_win()[0]
        if winner == 'O':
            return 1
        elif winner == 'X':
            return -1
        elif winner == 'Tie':
            return 0

        if is_maximizing:
            best_score = -float('inf')
            for r in range(3):
                for c in range(3):
                    if board[r][c] == '':
                        board[r][c] = 'O'
                        score = minimax(board, depth + 1, False)
                        board[r][c] = ''
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for r in range(3):
                for c in range(3):
                    if board[r][c] == '':
                        board[r][c] = 'X'
                        score = minimax(board, depth + 1, True)
                        board[r][c] = ''
                        best_score = min(score, best_score)
            return best_score

    best_score = -float('inf')
    move = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == '':
                board[r][c] = 'O'
                score = minimax(board, 0, False)
                board[r][c] = ''
                if score > best_score:
                    best_score = score
                    move = (r, c)
    if move:
        row, col = move
        board[row][col] = 'O'
        hit.play()

# Draw the grid
def draw_grid():
    """Draw a rounded Tic Tac Toe grid on the screen."""
    for i in range(1, 3):
        pygame.draw.rect(screen, gray, pygame.Rect(i*100-2, 0, 4, 300), border_radius=2)
        pygame.draw.rect(screen, gray, pygame.Rect(0, i*100-2, 300, 4), border_radius=2)

# Draw the X's and O's
def draw_marks():
    """Draw X and O marks on the board with color and centering."""
    for row in range(3):
        for col in range(3):
            rect = pygame.Rect(col*100, row*100, 100, 100)
            if board[row][col] == 'X':
                text = font.render('X', True, blue)
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)
            elif board[row][col] == 'O':
                text = font.render('O', True, black)
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)

def check_win():
    """Check for a win or tie. Returns (result, winning_line)"""
    # Check rows, columns, diagonals
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != '':
            return board[i][0], [(i, 0), (i, 1), (i, 2)]
        if board[0][i] == board[1][i] == board[2][i] != '':
            return board[0][i], [(0, i), (1, i), (2, i)]
    if board[0][0] == board[1][1] == board[2][2] != '':
        return board[0][0], [(0, 0), (1, 1), (2, 2)]
    if board[0][2] == board[1][1] == board[2][0] != '':
        return board[0][2], [(0, 2), (1, 1), (2, 0)]
    # Check for tie
    if all(board[r][c] != '' for r in range(3) for c in range(3)):
        return 'Tie', []
    return None, []

def draw_instructions():
    """Draw game instructions at the bottom of the screen."""
    instruction_text = instruction_font.render("Click to place your mark", True, black)
    screen.blit(instruction_text, (10, 320))

def draw_scoreboard():
    """Draw the scoreboard showing wins for X, O, and ties."""
    score_text = score_font.render(f"X: {score['X']}  O: {score['O']}  Tie: {score['Tie']}", True, black)
    screen.blit(score_text, (10, 340))

def draw_restart_button():
    """Draw the restart button and return its rectangle."""
    restart_rect = pygame.Rect(200, 320, 80, 30)
    pygame.draw.rect(screen, gray, restart_rect, border_radius=5)
    pygame.draw.rect(screen, black, restart_rect, 2, border_radius=5)
    restart_text = instruction_font.render("Restart", True, black)
    text_rect = restart_text.get_rect(center=restart_rect.center)
    screen.blit(restart_text, text_rect)
    return restart_rect

def draw_message_box(message):
    """Draw a message box with the given message."""
    # Create a semi-transparent overlay
    overlay = pygame.Surface((300, 300))
    overlay.set_alpha(128)
    overlay.fill(black)
    screen.blit(overlay, (0, 0))
    
    # Draw message box
    box_rect = pygame.Rect(50, 100, 200, 100)
    pygame.draw.rect(screen, white, box_rect, border_radius=10)
    pygame.draw.rect(screen, black, box_rect, 2, border_radius=10)
    
    # Draw message text
    message_text = title_font.render(message, True, black)
    text_rect = message_text.get_rect(center=box_rect.center)
    screen.blit(message_text, text_rect)


def main():
    pygame.mouse.set_visible(False)

    clock = pygame.time.Clock()
    player = "X"
    game_mode = select_game_mode()

    row = 1
    col = 1

    result = None
    winning_line = []

    while True:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.KEYDOWN:

                key = event.key

                if key == pygame.K_ESCAPE:
                    sys.exit()

                # move selection
                if key in (pygame.K_w, pygame.K_UP):
                    row = (row - 1) % 3

                elif key in (pygame.K_s, pygame.K_DOWN):
                    row = (row + 1) % 3

                elif key in (pygame.K_a, pygame.K_LEFT):
                    col = (col - 1) % 3

                elif key in (pygame.K_d, pygame.K_RIGHT):
                    col = (col + 1) % 3

                # restart board
                elif key == pygame.K_z:
                    board[:] = create_board()
                    player = "X"
                    result = None
                    winning_line = []

                # change game mode
                elif key == pygame.K_x:
                    game_mode = select_game_mode()
                    board[:] = create_board()
                    player = "X"
                    result = None
                    winning_line = []

                # place mark or start another round
                elif key in (
                    pygame.K_SPACE, pygame.K_RETURN
                ):

                    if result is not None:
                        board[:] = create_board()
                        player = "X"
                        result = None
                        winning_line = []

                    elif board[row][col] == "":
                        board[row][col] = player
                        hit.play()

                        result, winning_line = check_win()

                        if result is None:
                            player = "O" if player == "X" else "X"

                            if game_mode == 2 and player == "O":
                                computer_move()
                                result, winning_line = check_win()
                                player = "X"

                        if result is not None:
                            score[result] += 1
                            end.play()

        screen.fill(white)

        # highlight selected square
        pygame.draw.rect(
            screen, hover_color,
            (col * 100, row * 100, 100, 100),
            border_radius=15
        )

        draw_grid()
        draw_marks()

        pygame.draw.rect(
            screen, blue,
            (col * 100 + 3, row * 100 + 3, 94, 94),
            3, border_radius=10
        )

        # highlight winning squares
        for r, c in winning_line:
            pygame.draw.rect(
                screen, gold,
                (c * 100, r * 100, 100, 100),
                5, border_radius=15
            )

        if result is not None:
            message = "Tie!" if result == "Tie" else result + " wins!"
            message += " - FIRE to restart"
        else:
            message = player + "'s turn - FIRE to place"

        text = instruction_font.render(message, True, black)
        screen.blit(text, (10, 305))

        draw_scoreboard()

        text = instruction_font.render(
            "Z: Restart   X: Change mode", True, black
        )
        screen.blit(text, (10, 365))

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
