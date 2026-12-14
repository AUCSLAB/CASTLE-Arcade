
from interface import draw_menu, image_cache
import select
from evdev import InputDevice, ecodes
import pygame
import json
import subprocess
import sys
from pathlib import Path

# project configuration
BASE_DIR = Path(__file__).resolve().parent
GAMES_DIR = BASE_DIR / "games"
DISPLAY = 2

# interface colors
BACKGROUND = (15, 20, 30)
GOLD = (255, 210, 60)
WHITE = (245, 245, 245)
GRAY = (155, 165, 180)
CARD = (30, 40, 55)
SELECTED = (45, 55, 75)


# automatically find installed games
def load_games():
    games = []

    for folder in sorted(GAMES_DIR.iterdir()):
        metadata = folder / "game.json"
        entrypoint = folder / "main.py"

        if not metadata.is_file() or not entrypoint.is_file():
            continue

        try:
            with metadata.open() as file:
                game = json.load(file)

            game["folder"] = folder
            games.append(game)

        except (OSError, ValueError) as error:
            print("Could not load:", folder, error)

    return games


# initialize the arcade display
def setup_display():
    pygame.display.init()
    pygame.font.init()

    display = min(
        DISPLAY,
        pygame.display.get_num_displays() - 1
    )

    screen = pygame.display.set_mode(
        (0, 0), pygame.FULLSCREEN, display=display
    )

    pygame.display.set_caption("CASTLE Arcade")
    pygame.mouse.set_visible(False)

    return screen


# draw centered text
# cache fonts to improve menu performance
font_cache = {}


# draw centered text
def draw_text(screen, text, size, color, y):
    if size not in font_cache:
        font_cache[size] = pygame.font.Font(None, size)

    font = font_cache[size]
    image = font.render(text, True, color)

    rect = image.get_rect(
        center=(screen.get_width() // 2, y)
    )

    screen.blit(image, rect)


# launch a game as a separate process
def launch_game(game):
    print("Launching:", game["title"], flush=True)

    controller_path = (
        "/dev/input/by-id/"
        "usb-16c0_Teensy_Keyboard_Mouse_Joystick-event-kbd"
    )

    try:
        controller = InputDevice(controller_path)
        print("Controller connected", flush=True)

    except OSError as error:
        print("Controller error:", error, flush=True)
        return pygame.display.get_surface()

    pygame.display.quit()
    process = None
    try:
        process = subprocess.Popen([
            "/bin/bash",
            "/opt/castle-arcade/scripts/run-game.sh",
            str(game["folder"])
        ])

        print("Game started, PID:", process.pid, flush=True)

        while process.poll() is None:

            ready, _, _ = select.select(
                [controller.fd], [], [], 0.1
            )

            if not ready:
                continue

            try:
                events = list(controller.read())
            except BlockingIOError:
                continue

            for event in events:
                if (
                    event.type == ecodes.EV_KEY
                    and event.code == ecodes.KEY_ESC
                    and event.value == 1
                ):
                    print("OFF button detected", flush=True)
                    process.kill()
                    break

        process.wait()

        print("Game exit code:", process.returncode, flush=True)

    except OSError as error:
        print("Game error:", error, flush=True)

    finally:
        if process is not None:
            if process.poll() is None:
                process.kill()
            process.wait()

        controller.close()

    print("Returning to menu", flush=True)

    return setup_display()



def main():
    screen = setup_display()
    clock = pygame.time.Clock()

    games = load_games()
    selected = 0
    running = True

    # redraw only when the menu changes
    dirty = True

    library_stamp = GAMES_DIR.stat().st_mtime_ns
    last_check = 0

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_F12:
                    running = False

                elif event.key == pygame.K_r:
                    games = load_games()
                    selected = 0
                    image_cache.clear()
                    dirty = True

                elif games:

                    # previous game
                    if event.key in (
                        pygame.K_w,
                        pygame.K_UP
                    ):
                        selected = (selected - 1) % len(games)
                        dirty = True

                    # next game
                    elif event.key in (
                        pygame.K_s,
                        pygame.K_DOWN
                    ):
                        selected = (selected + 1) % len(games)
                        dirty = True

                    # previous page
                    elif event.key in (
                        pygame.K_a,
                        pygame.K_LEFT
                    ):
                        pages = (len(games) + 4) // 5
                        page = (selected // 5 - 1) % pages
                        selected = page * 5
                        dirty = True

                    # next page
                    elif event.key in (
                        pygame.K_d,
                        pygame.K_RIGHT
                    ):
                        pages = (len(games) + 4) // 5
                        page = (selected // 5 + 1) % pages
                        selected = page * 5
                        dirty = True

                    # launch selected game
                    elif event.key in (
                        pygame.K_SPACE,
                        pygame.K_RETURN,
                        pygame.K_1
                    ):
                        screen = launch_game(games[selected])
                        pygame.event.clear()
                        dirty = True
                        break

            elif event.type in (
                pygame.WINDOWEXPOSED,
                pygame.WINDOWRESTORED,
                pygame.WINDOWSIZECHANGED
            ):
                dirty = True

        # check for newly installed games
        now = pygame.time.get_ticks()

        if now - last_check >= 2000:
            last_check = now
            current_stamp = GAMES_DIR.stat().st_mtime_ns

            if current_stamp != library_stamp:
                library_stamp = current_stamp

                previous = (
                    games[selected]["folder"] if games else None
                )

                games = load_games()
                image_cache.clear()

                selected = next(
                    (
                        i for i, game in enumerate(games)
                        if game["folder"] == previous
                    ),
                    0
                )

                dirty = True
                print("Game library refreshed", flush=True)

        if dirty and running:
            draw_menu(screen, games, selected)
            pygame.display.flip()
            dirty = False

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
