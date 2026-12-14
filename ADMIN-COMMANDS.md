
# CASTLE Arcade - Administrator Command Reference

This document provides common administration, maintenance,
game management and troubleshooting commands.

Run administrative commands from an account with sudo access,
not from the restricted arcade account.

## 1. Enter Administrator Mode

Connect a keyboard and press:

    Ctrl + Alt + F3

Log in using your administrator account.

On the original arcade, the administrator account is:

    arcade_admin

Disable automatic arcade startup:

    sudo arcade-dev-mode
    sudo reboot

## 2. Enable Arcade Mode

    sudo arcade-kiosk-mode
    sudo reboot

The computer automatically boots into the arcade launcher.

## 3. Restart and Shut Down

Restart:

    sudo reboot

Shut down:

    sudo poweroff

## 4. Manually Launch the Arcade

From a graphical administrator desktop:

    python3 -u /opt/castle-arcade/launcher.py

Keyboard shortcuts:

- F12: Exit launcher in development mode.
- R: Refresh game library.
- Ctrl+C: Stop launcher from its terminal.

## 5. List Installed Games

List all game directories:

    ls -1 /opt/castle-arcade/games/

List enabled game titles:

    grep -H '"title"' /opt/castle-arcade/games/*/game.json

Count enabled games:

    find /opt/castle-arcade/games \
        -mindepth 2 -maxdepth 2 \
        -name game.json | wc -l

## 6. Delete a Game

Exit the game and disconnect the import USB first.

List installed games:

    ls /opt/castle-arcade/games/

Example: delete a game named galaxy_defender.

    sudo rm -rf -- /opt/castle-arcade/games/galaxy_defender

WARNING: This permanently deletes the game's installed files.
Always verify the exact folder name before running this command.

The launcher automatically refreshes after deletion.

Remove the corresponding game folder from the USB drive
as well, otherwise it may be automatically installed again.

Deleting a game does not delete its saved scores.

## 7. Disable a Game Without Deleting It

Example:

    sudo mv /opt/castle-arcade/games/galaxy_defender/game.json \
        /opt/castle-arcade/games/galaxy_defender/game.json.disabled

Press R in the launcher or restart the arcade.

This preserves the game files and saved scores.

## 8. Enable a Disabled Game

    sudo mv \
        /opt/castle-arcade/games/galaxy_defender/game.json.disabled \
        /opt/castle-arcade/games/galaxy_defender/game.json

Press R or restart the arcade.

## 9. Edit a Game Description or Author

    sudo nano /opt/castle-arcade/games/galaxy_defender/game.json

Example metadata:

    {
        "title": "Galaxy Defender",
        "author": "Student Name",
        "description": "Defend Earth against alien ships.",
        "controls": "Joystick: Move | FIRE: Shoot",
        "version": "1.0",
        "players": 1
    }

Validate the JSON file:

    python3 -m json.tool \
        /opt/castle-arcade/games/galaxy_defender/game.json

Press R or restart the launcher after editing metadata.

## 10. Change Game Artwork

Provide a PNG image named:

    thumbnail.png

Copy it into the installed game directory:

    sudo install -m 644 thumbnail.png \
        /opt/castle-arcade/games/galaxy_defender/thumbnail.png

Press R or restart the launcher.

## 11. Authorize a New USB Drive

Insert the new USB drive.

Identify its filesystem UUID:

    lsblk -o NAME,SIZE,FSTYPE,LABEL,UUID,TRAN,MOUNTPOINTS

The automatic importer expects a FAT filesystem.
FAT32 is recommended.

Stop automatic importing:

    sudo systemctl stop castle-arcade-usb.timer
    sudo systemctl stop castle-arcade-usb.service

Set the new UUID:

    echo 'YOUR-USB-UUID' | \
        sudo tee /etc/castle-arcade/usb-uuid

Clear the previous import state:

    sudo rm -f /run/castle-arcade-usb-imported

Restart automatic importing:

    sudo systemctl enable --now castle-arcade-usb.timer

Check the currently authorized USB:

    cat /etc/castle-arcade/usb-uuid

Only one USB filesystem UUID is authorized at a time.

Keep the approved USB under administrator control.
UUID authorization is not strong authentication.

## 12. Install Games Automatically Using USB

Prepare the USB with the following structure:

    USB/
    └── games/
        └── galaxy_defender/
            ├── main.py
            ├── game.json
            ├── thumbnail.png
            └── assets/

Only main.py and game.json are required.

Review the game source code before copying it to the USB.

Safely eject the USB from the preparation computer.
Insert it into the arcade.

The importer checks approximately every five seconds.
New games appear automatically after installation.

Existing game directories are skipped.

If a player is currently playing, the menu updates after
they return to the game library.

Allow the import to finish before removing the USB.

## 13. Install Games Manually

The source directory must contain a games/ subdirectory.

    sudo flock /run/castle-arcade-import.lock \
        /usr/local/sbin/arcade-import /path/to/usb

Example:

    sudo flock /run/castle-arcade-import.lock \
        /usr/local/sbin/arcade-import /media/admin/MYUSB

This works without authorizing the USB for automatic imports.

## 14. Update an Existing Game

The importer does not overwrite existing games.

Exit the game and disconnect the import USB.

Disable the automatic importer temporarily:

    sudo systemctl stop castle-arcade-usb.timer
    sudo systemctl stop castle-arcade-usb.service

Back up the existing game:

    sudo cp -a \
        /opt/castle-arcade/games/galaxy_defender \
        /root/galaxy_defender-backup

Remove the original:

    sudo rm -rf -- /opt/castle-arcade/games/galaxy_defender

Insert the USB containing the reviewed, updated version
and use the manual importer from Section 13.

Alternatively, restart automatic importing:

    sudo rm -f /run/castle-arcade-usb-imported
    sudo systemctl start castle-arcade-usb.timer

Verify that the updated game works.

Saved scores are stored separately and remain available
when the game folder name stays the same.

Keep the backup until the updated game has been tested.

## 15. Enable or Disable Automatic USB Imports

Disable:

    sudo systemctl disable --now castle-arcade-usb.timer
    sudo systemctl stop castle-arcade-usb.service

Enable:

    sudo systemctl enable --now castle-arcade-usb.timer

Check status:

    systemctl status castle-arcade-usb.timer

Run an immediate import check:

    sudo systemctl start castle-arcade-usb.service

Reset USB detection state when the importer is stopped:

    sudo rm -f /run/castle-arcade-usb-imported

## 16. Check USB Import Logs

Recent logs:

    sudo journalctl -u castle-arcade-usb.service -n 50

Live logs:

    sudo journalctl -fu castle-arcade-usb.service

Current boot logs:

    sudo journalctl -b -u castle-arcade-usb.service

Press Ctrl+C to exit live logs.

## 17. Manage High Scores and Saved Data

List saved files:

    sudo find /opt/castle-arcade/saves -type f

Production arcade saves:

    /opt/castle-arcade/saves/arcade/

Development saves:

    /opt/castle-arcade/saves/arcade_admin/

Read the Breakout high score:

    sudo cat \
        /opt/castle-arcade/saves/arcade/breakout/breakout_high_score.txt

Reset Breakout high scores:

    sudo rm -f \
        /opt/castle-arcade/saves/arcade/breakout/breakout_high_score.txt

Exit the game before deleting its saved data.

Reset all production saves for a specific game:

    sudo rm -rf -- \
        /opt/castle-arcade/saves/arcade/galaxy_defender

The game's save directory is recreated on its next launch.

WARNING: Deleted saved data cannot be recovered without a backup.

## 18. Display Configuration

List connected monitors:

    xrandr --listmonitors

List supported resolutions:

    xrandr --query

Configure the original arcade display:

    xrandr --output DP-3 --mode 1280x960 --rotate left

Restore development monitor arrangement on the original PC:

    xrandr --output DP-1 --auto --primary --rotate normal \
           --output DP-2 --auto --rotate normal --right-of DP-1 \
           --output DP-3 --auto --rotate left --right-of DP-2

The original arcade uses DP-3 at 960x1280 portrait.

Edit automatic startup display configuration:

    sudo nano /opt/castle-arcade/scripts/start-arcade.sh

Replacement computers may use different display connectors.

## 19. Controller Troubleshooting

List USB devices:

    lsusb

Locate Teensy controller devices:

    ls -l /dev/input/by-id/*Teensy*

Check controller permissions:

    getent group arcade-controls

    id arcade

Add an administrator to the controller group:

    sudo usermod -aG arcade-controls USERNAME

Log out and back in afterward.

Reload controller permissions:

    sudo udevadm control --reload-rules
    sudo udevadm trigger --subsystem-match=input

Controller firmware repository:

    https://github.com/AUCSLAB/Arcade-Buttons-Controller

## 20. Audio Troubleshooting

Run these commands from the graphical session being tested.

Check audio server:

    pactl info

List audio outputs:

    pactl list short sinks

Check current volume:

    pactl get-sink-volume @DEFAULT_SINK@

Set volume:

    pactl set-sink-volume @DEFAULT_SINK@ 70%

Unmute audio:

    pactl set-sink-mute @DEFAULT_SINK@ 0

Start PulseAudio if necessary:

    pulseaudio --start

## 21. Storage and Disk Management

List disks:

    lsblk -f

Check available disk space:

    df -h

Check dedicated game drive:

    findmnt /opt/castle-arcade/games

Mount configured drives:

    sudo mount -a

Check game collection size:

    sudo du -sh /opt/castle-arcade/games

Check saved data size:

    sudo du -sh /opt/castle-arcade/saves

Dedicated storage protection:

    /etc/castle-arcade/require-game-mount

Do not remove this marker unless intentionally migrating
to storage on the system drive.

Do not format or repartition any drive without a backup.

## 22. Create a Recovery Backup

Enter development mode, exit all games and disconnect
the import USB before backing up.

Stop automatic importing:

    sudo systemctl stop castle-arcade-usb.timer
    sudo systemctl stop castle-arcade-usb.service

Create an archive:

    sudo tar -czf "$HOME/CASTLE-Arcade-backup.tar.gz" \
        -C /opt/castle-arcade games saves

Make the archive accessible:

    sudo chown "$USER":"$(id -gn)" \
        "$HOME/CASTLE-Arcade-backup.tar.gz"

Verify archive contents:

    tar -tzf ~/CASTLE-Arcade-backup.tar.gz

Copy the backup to external storage.

Also record the authorized USB UUID and display configuration.

Restart USB importing if it was previously enabled:

    sudo systemctl start castle-arcade-usb.timer

## 23. Restore From a Recovery Backup

Install CASTLE Arcade on Debian 13 first.

Enter development mode and stop the USB import service.

Verify that any dedicated game drive is mounted.

Inspect the trusted backup:

    tar -tzf ~/CASTLE-Arcade-backup.tar.gz

Restore:

    sudo tar --no-same-owner -xzf \
        ~/CASTLE-Arcade-backup.tar.gz \
        -C /opt/castle-arcade/

Restore ownership:

    sudo chown -R root:root /opt/castle-arcade/games

    sudo chown -R arcade:arcade \
        /opt/castle-arcade/saves/arcade

    sudo chmod 700 /opt/castle-arcade/saves/arcade

Development save directories may require separate ownership
adjustments for the administrator on the replacement computer.

Restoring an archive may overwrite existing files.

Only restore trusted archives created by administrators.

Configure the approved USB and enable arcade mode.

## 24. Install on a Replacement Computer

Install Debian 13 with a graphical environment.

Download or clone the CASTLE Arcade repository.

From the extracted repository directory:

    chmod +x install.sh
    sudo ./install.sh

Configure the approved USB using Section 11.

Check the display connector and orientation.

Enable automatic arcade startup:

    sudo arcade-kiosk-mode
    sudo reboot

The installer requires internet access for Debian packages.

Normal arcade operation does not require internet access.

The installer has been syntax-validated but has not been
fully tested on replacement hardware.

## 25. Check System Services and Logs

LightDM display manager:

    systemctl status lightdm

LightDM logs:

    sudo journalctl -u lightdm -n 50

USB import timer:

    systemctl status castle-arcade-usb.timer

Failed system services:

    systemctl --failed

Current boot errors:

    sudo journalctl -b -p err

## 26. Important File Locations

| Location | Purpose |
|---|---|
| /opt/castle-arcade/ | Installed arcade software |
| /opt/castle-arcade/launcher.py | Game launcher |
| /opt/castle-arcade/interface.py | Graphical interface |
| /opt/castle-arcade/games/ | Installed games |
| /opt/castle-arcade/saves/ | Persistent saves |
| /opt/castle-arcade/scripts/ | Startup and sandbox scripts |
| /usr/local/sbin/arcade-import | Manual importer |
| /usr/local/sbin/arcade-usb-import | Automatic USB importer |
| /usr/local/sbin/arcade-dev-mode | Development mode |
| /usr/local/sbin/arcade-kiosk-mode | Arcade mode |
| /etc/castle-arcade/usb-uuid | Approved USB UUID |
| /etc/castle-arcade/require-game-mount | Dedicated storage protection |
| /etc/systemd/system/castle-arcade-usb.service | USB service |
| /etc/systemd/system/castle-arcade-usb.timer | USB timer |
| /etc/lightdm/lightdm.conf.d/ | Automatic login configuration |
| /etc/udev/rules.d/99-castle-arcade.rules | Controller permissions |

## 27. Security and Maintenance Rules

- Never give the arcade account sudo access.
- Never run student games as root.
- Review student source code before importing it.
- Keep the approved USB under administrator control.
- Preserve original game licenses and author credits.
- Back up games and saves before significant changes.
- Keep normal arcade operation offline.
- Do not publish passwords or machine-specific secrets.
- Do not treat Bubblewrap as complete protection against
  deliberately malicious games.

CASTLE Arcade is designed to be easy to maintain.
Advanced maintenance may require an external keyboard
and monitor.

Routine gameplay and USB game installation do not.

---

CASTLE Computer Science Lab
Alfred University
Version 1.0 - December 2026
