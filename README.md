
# CASTLE Arcade

A Linux-based arcade gaming platform developed for the CASTLE
Computer Science Lab at Alfred University.

CASTLE Arcade provides an offline gaming environment for classic
arcade games and student-developed Python games. The system boots
directly into a graphical game launcher and supports automatic
game installation using an authorized USB drive.

## Features

- Automatic startup into arcade mode
- Purple and gold graphical game launcher
- 14 preinstalled games
- Physical joystick and button support
- Simultaneous controller inputs
- Automatic USB game installation
- Automatic game library refresh
- Game descriptions, controls and thumbnails
- Persistent per-game save storage
- Restricted arcade user account
- Bubblewrap game sandbox
- Offline gameplay
- Automated installation script
- Student game development template
- Administrator maintenance and recovery commands

## Starter Games

| Game | Game |
|---|---|
| Asteroids | Pong |
| Breakout | Puyo Puyo |
| Car Race | Snake |
| Dig Dug | Space Invaders |
| Frogger | Tetris |
| Missile Command | Tic-Tac-Toe |
| Pac-Man | Torpedo Attack |

## System Requirements

- Debian 13 Linux
- Computer with graphical display output
- USB arcade controller or keyboard
- Display compatible with the arcade cabinet
- Administrator account with sudo access
- Internet access during initial package installation

Internet access is not required during normal arcade operation.

The installer currently targets Debian 13. Other distributions
may require modifications.

## Repository Structure

    CASTLE-Arcade/
    ├── install.sh
    ├── launcher.py
    ├── interface.py
    ├── README.md
    ├── config/
    ├── scripts/
    ├── games/
    ├── docs/
    └── templates/
        └── student_game/

### Main Components

- launcher.py: Game discovery, navigation and execution.
- interface.py: Graphical interface and game artwork.
- install.sh: Automated Debian installation.
- config/: Systemd, LightDM and controller configurations.
- scripts/: Game execution and administrator commands.
- games/: Starter game collection.
- templates/: Student game development examples.

## Installing on a Fresh Computer

Install Debian 13 with a graphical environment and create
an administrator account with sudo access.

Install Git:

    sudo apt update
    sudo apt install git

Clone the repository:

    git clone https://github.com/AUCSLAB/CASTLE-Arcade.git
    cd CASTLE-Arcade

The repository can also be downloaded as a ZIP archive and
extracted locally instead of using Git.

Run the installer:

    chmod +x install.sh
    sudo ./install.sh

The installer configures:

- Required software packages
- Restricted arcade account
- Controller permissions
- Graphical launcher
- Starter games
- Game sandbox
- Persistent save directories
- Automatic USB importing
- Arcade login session
- Administrator commands

The installer does not format drives or intentionally overwrite
existing game folders or saved scores.

A dedicated game drive is optional.

The installer has been syntax-validated but has not yet been
fully tested on a fresh replacement computer.

## Enable Arcade Mode

After installation:

    sudo arcade-kiosk-mode
    sudo reboot

The computer should automatically log in to the restricted
arcade account and display the game launcher.

No administrator login is required for normal gameplay.

## Return to Development Mode

Connect a keyboard and press:

    Ctrl + Alt + F3

Log in using your administrator account.

Run:

    sudo arcade-dev-mode
    sudo reboot

This disables automatic arcade login and restores the normal
login screen.

To return to arcade mode:

    sudo arcade-kiosk-mode
    sudo reboot

Do not give the restricted arcade account sudo access.

## Controller Configuration

The arcade uses a Teensy-based USB keyboard controller.

| Physical Control | Keyboard Mapping |
|---|---|
| Joystick Up | W |
| Joystick Down | S |
| Joystick Left | A |
| Joystick Right | D |
| Red FIRE | Space |
| Yellow ENTER | Enter |
| White Button 1 | Z |
| White Button 2 | X |
| Start Button 1 | 1 |
| Start Button 2 | 2 |
| OFF | Escape |

Menu navigation:

- Up and Down: Select game.
- Left and Right: Change page.
- FIRE or ENTER: Launch game.
- OFF: Return from game to menu.

Developer keyboard shortcuts:

- R: Reload game library.
- F12: Close launcher in development mode.

In kiosk mode the launcher automatically restarts if closed.

The controller firmware is maintained separately:

https://github.com/AUCSLAB/Arcade-Buttons-Controller

The controller firmware was modified to support simultaneous
button inputs without blocking other buttons.

## Display Configuration

The original arcade cabinet uses:

- Display output: DP-3
- Native resolution: 1280x960
- Rotation: Left
- Final orientation: 960x1280 portrait

The startup script automatically configures this display.

    /opt/castle-arcade/scripts/start-arcade.sh

If replacement hardware uses a different display connector,
inspect available outputs with:

    xrandr --query

Modify the startup script as necessary.

During arcade mode, other monitor outputs are disabled when
the DP-3 cabinet display is detected.

## Automatic USB Game Installation

The arcade supports automatic installation of new games from
an administrator-authorized USB drive.

A keyboard, external monitor or terminal is not required
for routine game imports.

### Authorizing a New USB Drive

Insert the USB drive into the computer.

Identify its filesystem UUID:

    lsblk -o NAME,SIZE,FSTYPE,LABEL,UUID,TRAN,MOUNTPOINTS

Locate the USB partition, not the internal system drive.

The current automatic importer expects a FAT filesystem.
FAT32 is recommended for compatibility.

Set the approved USB UUID:

    echo 'YOUR-USB-UUID' | sudo tee /etc/castle-arcade/usb-uuid

For example:

    echo '1234-ABCD' | sudo tee /etc/castle-arcade/usb-uuid

Reset the previous USB import state:

    sudo systemctl stop castle-arcade-usb.timer
    sudo systemctl stop castle-arcade-usb.service
    sudo rm -f /run/castle-arcade-usb-imported
    sudo systemctl start castle-arcade-usb.timer

The arcade now recognizes the newly authorized USB drive.

Only one USB filesystem UUID is authorized at a time.

Reformatting a USB drive may change its UUID, requiring
authorization again.

### Preparing the USB Drive

The USB must contain the following structure:

    USB/
    └── games/
        ├── galaxy_defender/
        │   ├── main.py
        │   ├── game.json
        │   ├── thumbnail.png
        │   └── assets/
        └── maze_runner/
            ├── main.py
            └── game.json

Each game must have its own uniquely named directory.

Required files:

- main.py
- game.json

Optional files:

- thumbnail.png
- README.md
- LICENSE
- Images, sounds and other game assets

Game folder names may contain letters, numbers,
underscores and hyphens.

Symbolic links and special files are not supported.

### Installing New Games

1. Review the student's game source code.
2. Copy the approved game folder into games/ on the USB.
3. Safely eject the USB from the preparation computer.
4. Insert the USB into the arcade.
5. Allow the import service to detect and install the game.
6. The game library automatically refreshes.

New games appear without restarting the computer.

If a game is currently running, the library refreshes
after the player returns to the menu.

The USB service checks for the approved drive approximately
every five seconds.

Allow copying to finish before removing the USB.

Existing game folders are skipped rather than overwritten.

### Manual Game Installation

Automatic USB importing is not required for manual imports.

From an administrator terminal:

    sudo arcade-import /path/to/submission

The supplied directory must contain a games/ subdirectory.

Example:

    sudo arcade-import /media/admin/MYUSB

### Disable Automatic USB Importing

    sudo systemctl disable --now castle-arcade-usb.timer

Re-enable it:

    sudo systemctl enable --now castle-arcade-usb.timer

### Check USB Import Logs

    sudo journalctl -u castle-arcade-usb.service -n 50

Follow logs in real time:

    sudo journalctl -fu castle-arcade-usb.service

Check the timer:

    systemctl status castle-arcade-usb.timer

## Game Metadata

Every game must include a game.json file.

Example:

    {
        "title": "Galaxy Defender",
        "author": "Student Name",
        "description": "Defend Earth against alien ships.",
        "controls": "Joystick: Move | FIRE: Shoot",
        "version": "1.0",
        "players": 1,
        "entrypoint": "main.py"
    }

The launcher automatically reads:

- title
- author
- description
- controls

The required entry point is currently main.py.

An optional thumbnail.png is automatically used as artwork.

If a thumbnail is not supplied, the launcher displays
a built-in game icon.

No launcher modifications are required to add new games.

## Student Game Development

A working example is included in:

    templates/student_game/

Copy this directory and rename it to your game name.

Update game.json with your information and modify main.py.

Games should:

- Use Python 3 and Pygame.
- Work entirely offline.
- Support the arcade keyboard mappings.
- Avoid requiring mouse input.
- Use fullscreen rendering.
- Include necessary assets.
- Maintain a reasonable frame rate.
- Include appropriate licensing and author credits.

Submit the completed game folder to a CASTLE Lab
administrator for review.

## Installed Game Location

All installed games are stored in:

    /opt/castle-arcade/games/

List installed game directories:

    ls -1 /opt/castle-arcade/games/

List enabled game titles:

    grep -H '"title"' /opt/castle-arcade/games/*/game.json

## Removing a Game

Exit the game before removing it.

Identify the exact game folder:

    ls /opt/castle-arcade/games/

For example, to remove a game named galaxy_defender:

    sudo rm -rf -- /opt/castle-arcade/games/galaxy_defender

The launcher automatically refreshes its game library.

WARNING: This permanently deletes the installed game files.
Double-check the directory before executing the command.

Remove the game from the import USB as well if you do not
want it to be installed again.

Saved scores are stored separately and are not automatically
deleted when removing a game.

## Temporarily Disabling a Game

To hide a game without deleting its files:

    sudo mv /opt/castle-arcade/games/galaxy_defender/game.json \
        /opt/castle-arcade/games/galaxy_defender/game.json.disabled

Restart the launcher or press R in development mode.

To enable the game again:

    sudo mv /opt/castle-arcade/games/galaxy_defender/game.json.disabled \
        /opt/castle-arcade/games/galaxy_defender/game.json

Restart the launcher or press R.

## Updating an Existing Game

The automatic importer intentionally skips installed games.

To replace an existing game:

1. Exit the game.
2. Back up its existing directory.
3. Remove the old installed game folder.
4. Import the updated game with the same folder name.

Saved scores remain in their separate save directory.

Review changes before installing an updated game.

## Persistent High Scores

Game save directories are located at:

    /opt/castle-arcade/saves/

Saves are separated by Linux user and game name.

For example:

    /opt/castle-arcade/saves/arcade/breakout/

Inside the game sandbox, the game's writable save directory
is available at:

    /save

The ARCADE_SAVE_DIR environment variable points to this
directory.

Python example:

    import os
    from pathlib import Path

    save_dir = Path(os.environ.get("ARCADE_SAVE_DIR", "."))
    score_file = save_dir / "high_score.txt"

Game developers should save important data promptly.

The physical OFF button forcibly terminates a running game,
so unsaved progress may be lost.

Persistent storage has been integrated into:

- Breakout
- Tetris
- Dig Dug
- Missile Command

Other games may require additional scoring functionality.

## Administrator Command Reference

| Command | Purpose |
|---|---|
| sudo arcade-kiosk-mode | Enable automatic arcade startup |
| sudo arcade-dev-mode | Disable automatic arcade startup |
| sudo arcade-import PATH | Manually import games |
| sudo reboot | Restart computer |
| sudo poweroff | Shut down computer |
| xrandr --query | Inspect display configuration |
| lsblk -f | Inspect storage and USB UUIDs |
| systemctl status castle-arcade-usb.timer | Check USB timer |
| sudo journalctl -u castle-arcade-usb.service | USB import logs |
| df -h | Check disk space |
| findmnt /opt/castle-arcade/games | Check dedicated game drive |

## Manual Launcher Testing

From a graphical administrator session:

    python3 -u /opt/castle-arcade/launcher.py

Use F12 or Ctrl+C to exit during development.

Ensure the controller is connected and the administrator
belongs to the arcade-controls group.

Check group membership:

    id -nG

Add an administrator to the group if necessary:

    sudo usermod -aG arcade-controls USERNAME

Log out and back in after modifying group membership.

## Backup and Recovery

Back up installed games, saved scores and machine-specific
configuration before replacing or reinstalling the computer.

Stop gameplay and disconnect the import USB before backing up.

Create a recovery archive:

    sudo tar -czf /tmp/CASTLE-Arcade-backup.tar.gz \
        -C /opt/castle-arcade games saves

Make the archive accessible to the administrator:

    sudo chown "$USER":"$(id -gn)" /tmp/CASTLE-Arcade-backup.tar.gz
    mv /tmp/CASTLE-Arcade-backup.tar.gz ~/

Copy the archive to external storage.

Also record:

- Authorized USB UUID
- Display connector and rotation
- Dedicated game storage configuration, if applicable

Inspect the backup:

    tar -tzf ~/CASTLE-Arcade-backup.tar.gz

### Restoring on Another Computer

1. Install Debian 13.
2. Download this repository.
3. Run the installation script.
4. Enter development mode.
5. Inspect the trusted recovery archive.
6. Restore the games and saves.
7. Configure the authorized USB.
8. Enable arcade mode.

Restore a trusted backup created by the commands above:

    sudo tar --no-same-owner -xzf \
        ~/CASTLE-Arcade-backup.tar.gz \
        -C /opt/castle-arcade/

This may overwrite existing game and save files.

Verify ownership and permissions after restoration:

    sudo chown -R root:root /opt/castle-arcade/games

    sudo chown -R arcade:arcade \
        /opt/castle-arcade/saves/arcade

    sudo chmod 700 /opt/castle-arcade/saves/arcade

Do not copy another computer's /etc/fstab blindly.
Disk identifiers may differ between computers.

## Troubleshooting

### Arcade Does Not Start

Return to development mode and run:

    python3 -u /opt/castle-arcade/launcher.py

Inspect any Python errors.

Check LightDM:

    systemctl status lightdm

    sudo journalctl -u lightdm -n 50

### USB Games Are Not Importing

Check the USB UUID:

    lsblk -f

    cat /etc/castle-arcade/usb-uuid

Check the USB folder structure.

Ensure the game contains main.py and game.json.

Check the USB import logs:

    sudo journalctl -u castle-arcade-usb.service -n 50

Existing games are skipped.

### Controller Does Not Work

Check whether the Teensy is detected:

    lsusb

    ls -l /dev/input/by-id/*Teensy*

Check controller group permissions:

    getent group arcade-controls

### No Audio

Check the PulseAudio service:

    pactl info

List audio outputs:

    pactl list short sinks

Check the physical speakers and audio connections.

### Incorrect Display Orientation

Inspect the display configuration:

    xrandr --query

For the original arcade hardware:

    xrandr --output DP-3 --mode 1280x960 --rotate left

### Dedicated Game Drive Is Not Mounted

Check:

    lsblk -f

    findmnt /opt/castle-arcade/games

    sudo mount -a

If using dedicated game storage, the following marker prevents
imports when that storage is unavailable:

    /etc/castle-arcade/require-game-mount

Do not remove this protection unless intentionally migrating
to single-drive storage.

## Security

CASTLE Arcade uses a restricted Linux account and Bubblewrap
to reduce the access available to games.

Games run with:

- Read-only game source directories
- Separate writable save directories
- Temporary filesystem storage
- Isolated network namespace
- Restricted filesystem access

The USB importer rejects symbolic links, special files,
invalid game directories and missing metadata.

However, this is not a complete security boundary against
malicious code. Games share access to graphical and audio
services.

USB UUID authorization is not cryptographic authentication.

Administrators must review games before installation and
retain physical control of the authorized USB drive.

Do not automatically install unreviewed student submissions.

## Source Code and Credits

Developed for the CASTLE Computer Science Lab at
Alfred University.

Starter game sources:

- https://github.com/yahayuta/pygame_samples
- https://github.com/MathMark/PacMan

Controller firmware:

- https://github.com/AUCSLAB/Arcade-Buttons-Controller

Original authors retain their respective credits and rights.

Third-party source licenses are included in the corresponding
game directories.

Third-party artwork, sounds and other assets should be checked
for redistribution permission before public publication.

## Development Status

Implemented and tested on the original arcade hardware:

- Controller firmware correction
- Simultaneous button inputs
- 14 playable games
- Graphical launcher
- Automatic USB imports and menu refresh
- Automatic kiosk startup
- Universal OFF button
- Persistent save storage integration

Further verification:

- Fresh installation on replacement hardware
- Numeric high-score persistence across all supported games
- Automatic USB imports during the final kiosk session
- Backup restoration testing
- Compatibility with additional Linux distributions

## Project Version

Version 1.0

December 2026

## Additional Documentation

- [Administrator Command Reference](ADMIN-COMMANDS.md)
- [Student Game Development Guide](templates/student_game/README.md)

The administrator command reference contains quick instructions
for installing, deleting, disabling and updating games,
authorizing USB drives, managing saved scores, troubleshooting,
backups and recovery.
# CASTLE-Arcade
