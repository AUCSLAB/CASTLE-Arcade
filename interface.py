
import pygame
from pathlib import Path
import math

# Alfred University inspired colors
BACKGROUND = (18, 12, 29)
PURPLE = (43, 28, 65)
LIGHT_PURPLE = (68, 43, 98)
GOLD = (255, 207, 75)
WHITE = (245, 242, 250)
GRAY = (175, 163, 192)
BORDER = (85, 65, 110)
DARK = (12, 9, 20)

PAGE_SIZE = 5

font_cache = {}
image_cache = {}

# game-specific controls
CONTROLS = {
    "asteroids": "Joystick: Rotate / Thrust | FIRE: Shoot",
    "breakout": "Joystick: Move paddle | FIRE: Restart",
    "car_race": "Joystick: Steer left / right",
    "digdug": "Joystick: Move | FIRE: Attack",
    "frogger": "Joystick: Move | X: Pause",
    "missile_command": "Joystick: Aim | FIRE: Shoot | 1/2/Z: Base",
    "pacman_classic": "Joystick: Move | FIRE: Restart",
    "pong": "Joystick: Move paddle up / down",
    "puyopuyo": "Joystick: Move | FIRE: Rotate",
    "snake": "Joystick: Move | FIRE: Start",
    "space_invaders": "Joystick: Move | FIRE: Shoot",
    "tetris": "Joystick: Move / Rotate | FIRE: Drop",
    "tictactoe": "Joystick: Select | FIRE: Place mark",
    "torpedo_attack": "FIRE: Launch torpedo"
}

ACCENTS = {
    "asteroids": (190, 195, 215),
    "breakout": (255, 110, 85),
    "car_race": (230, 65, 85),
    "digdug": (220, 160, 80),
    "frogger": (90, 220, 105),
    "missile_command": (255, 145, 65),
    "pacman_classic": (255, 220, 45),
    "pong": (230, 230, 245),
    "puyopuyo": (215, 100, 245),
    "snake": (95, 230, 135),
    "space_invaders": (100, 230, 160),
    "tetris": (90, 190, 255),
    "tictactoe": (100, 185, 255),
    "torpedo_attack": (75, 165, 245)
}


def get_font(size, bold=False):
    size = max(12, int(size))
    key = (size, bold)

    if key not in font_cache:
        font = pygame.font.Font(None, size)
        font.set_bold(bold)
        font_cache[key] = font

    return font_cache[key]


def text(screen, value, size, color, x, y,
         center=False, bold=False, max_width=None):

    font = get_font(size, bold)
    image = font.render(str(value), True, color)

    # prevent long text from overflowing
    if max_width:
        while image.get_width() > max_width and size > 12:
            size -= 1
            font = get_font(size, bold)
            image = font.render(str(value), True, color)

    rect = image.get_rect()

    if center:
        rect.center = (int(x), int(y))
    else:
        rect.midleft = (int(x), int(y))

    screen.blit(image, rect)


def wrapped_text(screen, value, size, color, rect):
    font = get_font(size)
    words = str(value).split()
    lines = []
    line = ""

    for word in words:
        candidate = (line + " " + word).strip()

        if font.size(candidate)[0] <= rect.width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word

    if line:
        lines.append(line)

    y = rect.top
    line_height = font.get_linesize()

    for line in lines:
        if y + line_height > rect.bottom:
            break

        image = font.render(line, True, color)
        screen.blit(image, (rect.x, y))
        y += line_height


# generate offline arcade icons
def make_icon(name, size):
    surface = pygame.Surface((100, 100))
    surface.fill(DARK)

    accent = ACCENTS.get(name, GOLD)

    if name == "pacman_classic":

        pygame.draw.rect(
            surface, (60, 75, 225),
            (7, 7, 86, 86), 3, border_radius=8
        )

        pygame.draw.circle(surface, accent, (36, 48), 23)

        pygame.draw.polygon(
            surface, DARK,
            [(36, 48), (65, 31), (65, 65)]
        )

        for x in (65, 77, 89):
            pygame.draw.circle(surface, WHITE, (x, 48), 3)

    elif name == "snake":

        for x, y in [(24, 70), (24, 50), (44, 50),
                     (64, 50), (64, 30)]:

            pygame.draw.rect(
                surface, accent,
                (x - 8, y - 8, 17, 17),
                border_radius=4
            )

        pygame.draw.circle(surface, (255, 75, 90), (83, 73), 7)

    elif name == "tetris":

        blocks = [
            (20, 65, (85, 190, 255)),
            (20, 45, (85, 190, 255)),
            (20, 25, (85, 190, 255)),
            (40, 65, (85, 190, 255)),
            (60, 65, GOLD),
            (80, 65, GOLD),
            (60, 45, GOLD),
            (80, 45, GOLD)
        ]

        for x, y, color in blocks:
            pygame.draw.rect(
                surface, color,
                (x - 8, y, 17, 17),
                border_radius=2
            )

    elif name == "breakout":

        colors = [
            (255, 80, 90), GOLD, (80, 210, 150)
        ]

        for row in range(3):
            for col in range(4):
                pygame.draw.rect(
                    surface, colors[row],
                    (8 + col * 22, 13 + row * 13, 19, 10),
                    border_radius=2
                )

        pygame.draw.circle(surface, WHITE, (64, 63), 5)
        pygame.draw.rect(surface, accent, (27, 83, 46, 7))

    elif name == "pong":

        for y in range(8, 95, 15):
            pygame.draw.rect(surface, BORDER, (48, y, 3, 8))

        pygame.draw.rect(surface, WHITE, (12, 20, 7, 32))
        pygame.draw.rect(surface, WHITE, (81, 50, 7, 32))
        pygame.draw.circle(surface, GOLD, (54, 39), 5)

    elif name == "space_invaders":

        for x in (25, 50, 75):
            for y in (22, 43):

                pygame.draw.rect(
                    surface, accent,
                    (x - 8, y, 16, 10)
                )

                pygame.draw.rect(
                    surface, accent,
                    (x - 11, y + 4, 22, 5)
                )

                pygame.draw.rect(
                    surface, DARK,
                    (x - 5, y + 3, 3, 3)
                )

                pygame.draw.rect(
                    surface, DARK,
                    (x + 2, y + 3, 3, 3)
                )

        pygame.draw.polygon(
            surface, GOLD,
            [(50, 72), (36, 88), (64, 88)]
        )

    elif name == "asteroids":

        pygame.draw.polygon(
            surface, WHITE,
            [(48, 18), (31, 61), (48, 51), (65, 61)],
            3
        )

        pygame.draw.polygon(
            surface, accent,
            [(14, 18), (27, 8), (35, 20),
             (26, 35), (10, 29)],
            2
        )

        pygame.draw.polygon(
            surface, accent,
            [(70, 64), (87, 60), (95, 75),
             (85, 92), (66, 82)],
            2
        )

    elif name == "car_race":

        pygame.draw.rect(surface, (55, 55, 65), (18, 0, 64, 100))

        for y in range(0, 100, 23):
            pygame.draw.rect(surface, WHITE, (48, y, 4, 12))

        pygame.draw.rect(
            surface, accent,
            (30, 48, 20, 38), border_radius=5
        )

        pygame.draw.rect(surface, DARK, (34, 54, 12, 9))

        pygame.draw.rect(
            surface, GOLD,
            (58, 11, 17, 30), border_radius=4
        )

    elif name == "tictactoe":

        for i in (33, 66):
            pygame.draw.line(surface, BORDER, (i, 7), (i, 93), 3)
            pygame.draw.line(surface, BORDER, (7, i), (93, i), 3)

        pygame.draw.line(surface, accent, (9, 9), (25, 25), 4)
        pygame.draw.line(surface, accent, (25, 9), (9, 25), 4)
        pygame.draw.circle(surface, GOLD, (50, 50), 11, 4)
        pygame.draw.line(surface, accent, (74, 74), (91, 91), 4)
        pygame.draw.line(surface, accent, (91, 74), (74, 91), 4)

    elif name == "puyopuyo":

        colors = [
            (245, 80, 100),
            (80, 210, 120),
            (100, 150, 255),
            (225, 110, 240)
        ]

        for i, (x, y) in enumerate(
            [(30, 75), (65, 75), (30, 43), (65, 43)]
        ):

            pygame.draw.circle(surface, colors[i], (x, y), 15)
            pygame.draw.circle(surface, WHITE, (x - 4, y - 3), 4)
            pygame.draw.circle(surface, WHITE, (x + 5, y - 3), 4)

    elif name == "frogger":

        pygame.draw.rect(surface, (55, 55, 65), (0, 20, 100, 58))

        for x in range(0, 100, 24):
            pygame.draw.rect(surface, WHITE, (x, 47, 12, 3))

        pygame.draw.rect(surface, (230, 75, 75), (9, 27, 32, 14))
        pygame.draw.rect(surface, GOLD, (60, 57, 30, 14))
        pygame.draw.circle(surface, accent, (50, 84), 12)

    elif name == "digdug":

        pygame.draw.rect(surface, (105, 65, 40), (0, 20, 100, 80))

        pygame.draw.rect(surface, DARK, (35, 20, 30, 70))
        pygame.draw.rect(surface, DARK, (35, 58, 65, 25))

        pygame.draw.circle(surface, WHITE, (50, 45), 12)
        pygame.draw.rect(surface, accent, (41, 53, 18, 20))
        pygame.draw.circle(surface, (235, 70, 70), (84, 70), 9)

    elif name == "missile_command":

        pygame.draw.line(surface, (245, 80, 80), (15, 8), (55, 65), 3)
        pygame.draw.line(surface, accent, (80, 91), (55, 45), 3)
        pygame.draw.circle(surface, GOLD, (55, 45), 16, 3)

        for x in (8, 30, 52, 74):
            pygame.draw.rect(surface, WHITE, (x, 84, 15, 13))

    elif name == "torpedo_attack":

        pygame.draw.rect(surface, (25, 80, 135), (0, 48, 100, 52))

        pygame.draw.polygon(
            surface, accent,
            [(15, 35), (85, 35), (73, 49), (28, 49)]
        )

        pygame.draw.rect(surface, WHITE, (40, 24, 20, 11))

        pygame.draw.line(surface, GOLD, (50, 92), (50, 62), 5)

    else:

        # fallback icon for future student games
        pygame.draw.rect(
            surface, accent,
            (15, 30, 70, 40), 3, border_radius=14
        )

        pygame.draw.line(surface, WHITE, (26, 50), (46, 50), 5)
        pygame.draw.line(surface, WHITE, (36, 40), (36, 60), 5)

        pygame.draw.circle(surface, GOLD, (65, 43), 5)
        pygame.draw.circle(surface, accent, (75, 57), 5)

    return pygame.transform.smoothscale(surface, (size, size))


def get_icon(game, size):
    folder = game["folder"]
    key = (str(folder), size)

    if key not in image_cache:

        # students can provide their own thumbnail
        thumbnail = folder / "thumbnail.png"

        if thumbnail.is_file() and not thumbnail.is_symlink():
            try:
                image = pygame.image.load(str(thumbnail))
                w, h = image.get_size()

                scale = min(size / w, size / h)

                image = pygame.transform.smoothscale(
                    image,
                    (max(1, int(w * scale)),
                     max(1, int(h * scale)))
                )

                icon = pygame.Surface((size, size))
                icon.fill(DARK)
                icon.blit(
                    image,
                    image.get_rect(center=(size // 2, size // 2))
                )

                image_cache[key] = icon

            except (pygame.error, OSError):
                image_cache[key] = make_icon(folder.name, size)

        else:
            image_cache[key] = make_icon(folder.name, size)

    return image_cache[key]


def draw_menu(screen, games, selected):
    width, height = screen.get_size()

    screen.fill(BACKGROUND)

    margin = int(width * 0.055)
    content_width = width - margin * 2

    # header
    text(
        screen, "ALFRED UNIVERSITY",
        width * 0.035, GRAY,
        width // 2, height * 0.035,
        center=True
    )

    text(
        screen, "CASTLE ARCADE",
        width * 0.09, GOLD,
        width // 2, height * 0.085,
        center=True, bold=True
    )

    text(
        screen, "PLAY  /  COMPETE  /  CREATE",
        width * 0.027, GRAY,
        width // 2, height * 0.127,
        center=True
    )

    pygame.draw.line(
        screen, BORDER,
        (margin, int(height * 0.153)),
        (width - margin, int(height * 0.153)), 2
    )

    text(
        screen, "GAME LIBRARY",
        width * 0.036, WHITE,
        margin, height * 0.181, bold=True
    )

    text(
        screen, f"{len(games)} GAMES",
        width * 0.031, GOLD,
        width - margin - width * 0.20,
        height * 0.181
    )

    if not games:
        text(
            screen, "No games installed",
            width * 0.05, WHITE,
            width // 2, height // 2,
            center=True
        )
        return

    start = (selected // PAGE_SIZE) * PAGE_SIZE

    card_height = int(height * 0.102)
    gap = int(height * 0.010)
    list_top = int(height * 0.213)

    # game cards
    for position, index in enumerate(
        range(start, min(start + PAGE_SIZE, len(games)))
    ):

        game = games[index]
        active = index == selected

        rect = pygame.Rect(
            margin,
            list_top + position * (card_height + gap),
            content_width,
            card_height
        )

        pygame.draw.rect(
            screen,
            LIGHT_PURPLE if active else PURPLE,
            rect,
            border_radius=12
        )

        if active:
            pygame.draw.rect(
                screen, GOLD, rect, 3, border_radius=12
            )

        icon_size = int(card_height * 0.78)
        icon = get_icon(game, icon_size)

        screen.blit(
            icon,
            (rect.x + 15, rect.centery - icon_size // 2)
        )

        text_x = rect.x + icon_size + 32
        available = rect.right - text_x - 45

        text(
            screen, game.get("title", "Untitled"),
            width * 0.054,
            GOLD if active else WHITE,
            text_x, rect.y + card_height * 0.34,
            bold=True, max_width=available
        )

        text(
            screen, game.get("author", "Unknown"),
            width * 0.028, GRAY,
            text_x, rect.y + card_height * 0.72,
            max_width=available
        )

        if active:
            pygame.draw.polygon(
                screen, GOLD,
                [
                    (rect.right - 30, rect.centery - 11),
                    (rect.right - 30, rect.centery + 11),
                    (rect.right - 15, rect.centery)
                ]
            )

    # page indicators
    page = selected // PAGE_SIZE + 1
    total_pages = math.ceil(len(games) / PAGE_SIZE)

    text(
        screen, f"<   PAGE {page} OF {total_pages}   >",
        width * 0.031, GOLD,
        width // 2, height * 0.784,
        center=True
    )

    # selected game details
    game = games[selected]

    info = pygame.Rect(
        margin,
        int(height * 0.81),
        content_width,
        int(height * 0.125)
    )

    pygame.draw.rect(
        screen, PURPLE, info, border_radius=10
    )

    pygame.draw.rect(
        screen, BORDER, info, 2, border_radius=10
    )

    text(
        screen, "HOW TO PLAY",
        width * 0.029, GOLD,
        info.x + 18, info.y + info.height * 0.18,
        bold=True
    )

    wrapped_text(
        screen,
        game.get("description", "A CASTLE Arcade game."),
        int(width * 0.032),
        WHITE,
        pygame.Rect(
            info.x + 18,
            info.y + int(info.height * 0.32),
            info.width - 36,
            int(info.height * 0.39)
        )
    )

    controls = game.get(
        "controls",
        CONTROLS.get(game["folder"].name, "Use arcade controls")
    )

    text(
        screen, controls,
        width * 0.027, GRAY,
        info.x + 18, info.y + info.height * 0.82,
        max_width=info.width - 36
    )

    # footer
    text(
        screen, "JOYSTICK: SELECT    |    FIRE / ENTER: PLAY",
        width * 0.03, GOLD,
        width // 2, height * 0.957,
        center=True, max_width=content_width
    )

    text(
        screen, "BUILT BY CASTLE LAB",
        width * 0.023, GRAY,
        width // 2, height * 0.983,
        center=True
    )
