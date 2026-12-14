
# CASTLE Arcade - Student Game Template
# Alfred University | CASTLE Computer Science Lab
#
# This example game teaches the basics of Pygame.
# Move the player around the screen and collect coins to earn points.
#
# Students are encouraged to modify this code and create their own games.

import pygame
import random


# ============================================================
# 1. INITIALIZE PYGAME
# ============================================================

# Initialize Pygame's modules, including graphics, sound, and input.
pygame.init()

# Set the internal resolution of the game.
# The arcade has a portrait (vertical) screen.
# Pygame automatically scales the game to fit the display.
width, height = 480, 640

# Create the game window.
# FULLSCREEN makes the game occupy the entire screen.
# SCALED allows the game to scale while keeping its proportions.
# The display selection supports both the arcade and development computers.
screen = pygame.display.set_mode(
    (width, height),
    pygame.FULLSCREEN | pygame.SCALED,
    display=min(2, pygame.display.get_num_displays() - 1)
)

# Set the window title.
# Change this to the name of your own game.
pygame.display.set_caption("My Arcade Game")

# Hide the mouse cursor because the arcade uses physical buttons.
pygame.mouse.set_visible(False)

# The clock controls how fast the game loop runs.
clock = pygame.time.Clock()

# Create a font for displaying text.
# None uses Pygame's default font, and 36 is the font size.
font = pygame.font.Font(None, 36)


# ============================================================
# 2. COLORS
# ============================================================

# Colors in Pygame use RGB values: (red, green, blue).
# Each value ranges from 0 to 255.
# You can change these colors to customize your game.

background_color = (18, 12, 29)
player_color = (150, 90, 220)
coin_color = (255, 207, 75)
text_color = (255, 255, 255)


# ============================================================
# 3. CREATE GAME OBJECTS
# ============================================================

# pygame.Rect(x, y, width, height) creates a rectangle.
#
# x and y represent the object's position on the screen.
# The top-left corner of the screen is (0, 0).
# Increasing x moves right, and increasing y moves down.

# Create the player near the center of the screen.
player = pygame.Rect(220, 300, 30, 30)

# Create a coin for the player to collect.
# Although we draw it as a circle, a rectangle is used
# to track its position and detect collisions.
coin = pygame.Rect(100, 100, 20, 20)

# The player's starting score.
score = 0

# Number of pixels the player moves each frame.
# Increase this number to make the player move faster.
speed = 5

# Controls whether the game loop continues running.
running = True


# ============================================================
# 4. MAIN GAME LOOP
# ============================================================

# Most games follow this basic structure:
#
# 1. Handle player input.
# 2. Update game objects.
# 3. Check collisions and game rules.
# 4. Draw everything on the screen.
# 5. Control the frame rate.
#
# This loop repeats until running becomes False.

while running:

    # --------------------------------------------------------
    # 4.1 HANDLE EVENTS
    # --------------------------------------------------------

    # Pygame events include keyboard presses, button releases,
    # window closing events, and other system interactions.

    for event in pygame.event.get():

        # Stop the game when the window is closed.
        if event.type == pygame.QUIT:
            running = False

        # KEYDOWN occurs when a keyboard key is pressed.
        if event.type == pygame.KEYDOWN:

            # Escape allows developers to exit the game.
            # The physical arcade OFF button also uses Escape.
            # The arcade launcher independently handles OFF
            # to return players to the game selection menu.
            if event.key == pygame.K_ESCAPE:
                running = False

            # Example: detect the red FIRE button.
            # Uncomment and add your own action here.
            #
            # if event.key == pygame.K_SPACE:
            #     print("FIRE button pressed")


    # --------------------------------------------------------
    # 4.2 PLAYER MOVEMENT
    # --------------------------------------------------------

    # Get the current state of every keyboard key.
    # This allows continuous movement while a key is held down.
    keys = pygame.key.get_pressed()

    # The arcade controller behaves like a USB keyboard.
    #
    # Arcade control mappings:
    # Joystick Up:     W
    # Joystick Down:   S
    # Joystick Left:   A
    # Joystick Right:  D
    # Red FIRE:        Space
    # Yellow ENTER:    Enter
    # White Button 1:  Z
    # White Button 2:  X
    # Start Button 1:  1
    # Start Button 2:  2
    # OFF:             Escape

    # Move the player upward.
    if keys[pygame.K_w]:
        player.y -= speed

    # Move the player downward.
    if keys[pygame.K_s]:
        player.y += speed

    # Move the player to the left.
    if keys[pygame.K_a]:
        player.x -= speed

    # Move the player to the right.
    if keys[pygame.K_d]:
        player.x += speed

    # Prevent the player from moving outside the game screen.
    player.clamp_ip(screen.get_rect())

    # Separate if statements allow multiple directions to be
    # processed simultaneously, enabling diagonal movement.


    # --------------------------------------------------------
    # 4.3 COLLISION DETECTION
    # --------------------------------------------------------

    # colliderect() checks whether two rectangles overlap.
    # Here, we check whether the player touches the coin.

    if player.colliderect(coin):

        # Award one point when the player collects the coin.
        score += 1

        # Move the coin to a new random position.
        # Subtract its dimensions to keep it inside the screen.
        coin.x = random.randint(0, width - coin.width)

        # Keep the coin below the score display.
        coin.y = random.randint(50, height - coin.height)

        # You could add more actions here, such as:
        # - Playing a sound effect.
        # - Increasing the player's speed.
        # - Adding enemies.
        # - Advancing to the next level.


    # --------------------------------------------------------
    # 4.4 DRAW THE GAME
    # --------------------------------------------------------

    # Clear the previous frame by filling the screen
    # with the background color.
    screen.fill(background_color)

    # Draw the player as a rectangle.
    pygame.draw.rect(screen, player_color, player)

    # Draw the coin as a circle.
    # The circle is centered inside the coin's rectangle.
    # The final argument is the circle's radius.
    pygame.draw.circle(screen, coin_color, coin.center, 10)

    # Convert the current score into a text image.
    text = font.render(f"Score: {score}", True, text_color)

    # Draw the score near the top-left corner.
    screen.blit(text, (15, 15))


    # --------------------------------------------------------
    # 4.5 UPDATE THE DISPLAY
    # --------------------------------------------------------

    # Display everything that was drawn during this frame.
    pygame.display.flip()

    # Limit the game to a maximum of 60 frames per second.
    # Without this, the game could run too fast and consume
    # unnecessary CPU resources.
    clock.tick(60)


# ============================================================
# 5. CLEAN UP
# ============================================================

# Release Pygame resources when the game exits.
pygame.quit()


# ============================================================
# ADDITIONAL DEVELOPMENT TIPS
# ============================================================
#
# CUSTOMIZING YOUR GAME:
#
# - Change the colors, player size, and movement speed.
# - Add enemies, obstacles, projectiles, or additional coins.
# - Create a countdown timer or multiple levels.
# - Add sound effects and background music.
# - Create a start screen and a game-over screen.
#
#
# LOADING IMAGES:
#
# Place your images in the assets folder.
#
# Example:
#
# from pathlib import Path
#
# assets_dir = Path(__file__).resolve().parent / "assets"
# player_image = pygame.image.load(str(assets_dir / "player.png"))
#
# Draw the image instead of the rectangle:
#
# screen.blit(player_image, player.topleft)
#
#
# LOADING SOUNDS:
#
# Place your sound files in the assets folder.
#
# Example:
#
# coin_sound = pygame.mixer.Sound(str(assets_dir / "coin.wav"))
#
# Play the sound when the player collects a coin:
#
# coin_sound.play()
#
#
# SAVING HIGH SCORES:
#
# The arcade provides a writable save directory for each game.
# Game source files and assets are read-only inside the sandbox.
#
# Example:
#
# import os
# from pathlib import Path
#
# save_dir = Path(os.environ.get("ARCADE_SAVE_DIR", "."))
# score_file = save_dir / "high_score.txt"
#
# Save a score:
#
# score_file.write_text(str(score))
#
# Read a previously saved score:
#
# if score_file.exists():
#     high_score = int(score_file.read_text())
#
# Save important data during gameplay because the physical
# OFF button may terminate the game immediately.
#
#
# BEFORE SUBMITTING YOUR GAME:
#
# 1. Update game.json with your game information.
# 2. Test all keyboard controls.
# 3. Make sure your game works without internet access.
# 4. Include all necessary assets.
# 5. Optionally add thumbnail.png for the arcade menu.
# 6. Submit your game folder to a CASTLE Lab administrator.
#
# Have fun building your own arcade game!
