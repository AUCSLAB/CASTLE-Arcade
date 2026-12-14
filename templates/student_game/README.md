# CASTLE Arcade Student Game Template

This template is a starting point for developing games
for the Alfred University CASTLE Arcade.

## Requirements

- Python 3
- Pygame

## Files

- main.py: Game entry point.
- game.json: Title, author, description and controls.
- thumbnail.png: Optional menu artwork.
- assets/: Optional images, sounds and other resources.

## Arcade controls

| Control | Keyboard input |
|---------|----------------|
| Joystick up | W |
| Joystick down | S |
| Joystick left | A |
| Joystick right | D |
| Red FIRE | Space |
| Yellow ENTER | Enter |
| White buttons | Z and X |
| Start buttons | 1 and 2 |
| OFF | Escape |

## Development

Run the game locally with:

    python3 main.py

Games should support keyboard input, fullscreen rendering
and approximately 60 frames per second.

Games must work offline and cannot require mouse input.

Game files are read-only inside the arcade sandbox.
Use the ARCADE_SAVE_DIR environment variable for
persistent scores and other saved data.

## Submission

1. Rename the student_game folder to a unique game name.
2. Update game.json with your information.
3. Test the game.
4. Include any necessary assets and license information.
5. Submit the folder to a CASTLE Lab administrator for review.

After approval, the administrator copies the game folder
into the games directory on the authorized USB drive.

Insert the USB into the arcade. New games are imported
automatically and appear in the arcade menu.

Existing game folders are not overwritten.
