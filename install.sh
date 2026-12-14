
#!/bin/bash

set -euo pipefail

# CASTLE Arcade installer
# Target platform: Debian 13

if [[ $EUID -ne 0 ]]; then
    echo "Run this installer with sudo."
    exit 1
fi

SOURCE="$(cd "$(dirname "$0")" && pwd)"
DEST="/opt/castle-arcade"
CONFIG="/etc/castle-arcade"

echo "=================================="
echo "      CASTLE Arcade Installer"
echo "=================================="

# verify operating system
source /etc/os-release

if [[ "$ID" != "debian" || "$VERSION_ID" != "13" ]]; then
    echo "This installer targets Debian 13."
    exit 1
fi

# install required packages
echo "Installing dependencies..."

apt-get update

apt-get install -y \
    python3 \
    python3-pygame \
    python3-evdev \
    python3-numpy \
    bubblewrap \
    lightdm \
    openbox \
    xserver-xorg \
    x11-xserver-utils \
    pulseaudio \
    pulseaudio-utils \
    fonts-dejavu \
    udisks2 \
    rsync \
    git \
    util-linux

# create restricted arcade account
echo "Creating arcade account..."

if ! id arcade >/dev/null 2>&1; then
    useradd -m -s /bin/bash arcade
fi

groupadd -f arcade-controls

usermod -aG arcade-controls arcade

if [[ -n "${SUDO_USER:-}" && "$SUDO_USER" != "root" ]]; then
    usermod -aG arcade-controls "$SUDO_USER"
fi

# create project directories
echo "Creating directories..."

install -d -m 755 "$DEST"
install -d -m 755 "$DEST/scripts"
install -d -m 755 "$DEST/games"
install -d -m 755 "$DEST/saves"
install -d -m 755 "$CONFIG"

# protect dedicated game storage if configured
if mountpoint -q "$DEST/games" ||
   findmnt --fstab --mountpoint "$DEST/games" >/dev/null 2>&1; then

    touch "$CONFIG/require-game-mount"

    if ! mountpoint -q "$DEST/games"; then
        echo "Dedicated game storage is not mounted."
        exit 1
    fi
fi

# create persistent save directories
install -d -m 700 \
    -o arcade -g "$(id -gn arcade)" \
    "$DEST/saves/arcade"

if [[ -n "${SUDO_USER:-}" && "$SUDO_USER" != "root" ]]; then
    install -d -m 700 \
        -o "$SUDO_USER" -g "$(id -gn "$SUDO_USER")" \
        "$DEST/saves/$SUDO_USER"
fi

# install launcher and interface
echo "Installing arcade software..."

install -m 644 "$SOURCE/launcher.py" "$DEST/launcher.py"
install -m 644 "$SOURCE/interface.py" "$DEST/interface.py"

install -m 755 \
    "$SOURCE/scripts/run-game.sh" \
    "$DEST/scripts/run-game.sh"

install -m 755 \
    "$SOURCE/scripts/start-arcade.sh" \
    "$DEST/scripts/start-arcade.sh"

# install administrative commands
for command in \
    arcade-import \
    arcade-usb-import \
    arcade-dev-mode \
    arcade-kiosk-mode
do
    install -m 755 \
        "$SOURCE/scripts/$command" \
        "/usr/local/sbin/$command"
done

# install starter games without overwriting existing games
echo "Installing starter games..."

flock /run/castle-arcade-import.lock \
    /usr/local/sbin/arcade-import "$SOURCE"

# install controller permissions
echo "Configuring controller..."

install -m 644 \
    "$SOURCE/config/99-castle-arcade.rules" \
    /etc/udev/rules.d/99-castle-arcade.rules

udevadm control --reload-rules
udevadm trigger --subsystem-match=input

# install arcade session
echo "Configuring arcade session..."

install -d /usr/share/xsessions
install -d /etc/lightdm/lightdm.conf.d

install -m 644 \
    "$SOURCE/config/castle-arcade.desktop" \
    /usr/share/xsessions/castle-arcade.desktop

# preserve existing kiosk mode configuration
if [[ ! -f /etc/lightdm/lightdm.conf.d/50-castle-arcade.conf ]]; then
    install -m 644 \
        "$SOURCE/config/50-castle-arcade.conf" \
        /etc/lightdm/lightdm.conf.d/50-castle-arcade.conf.disabled
fi

# install automatic USB importing
echo "Configuring USB importing..."

install -m 644 \
    "$SOURCE/config/castle-arcade-usb.service" \
    /etc/systemd/system/castle-arcade-usb.service

install -m 644 \
    "$SOURCE/config/castle-arcade-usb.timer" \
    /etc/systemd/system/castle-arcade-usb.timer

# preserve existing approved USB configuration
if [[ ! -f "$CONFIG/usb-uuid" ]]; then
    touch "$CONFIG/usb-uuid"
fi

chmod 644 "$CONFIG/usb-uuid"

# enable services
systemctl daemon-reload
systemctl enable --now castle-arcade-usb.timer
systemctl enable lightdm.service
systemctl set-default graphical.target

echo
echo "=================================="
echo "      Installation complete"
echo "=================================="
echo
echo "Configure an approved USB UUID in:"
echo "  /etc/castle-arcade/usb-uuid"
echo
echo "To enable arcade mode:"
echo "  sudo arcade-kiosk-mode"
echo "  sudo reboot"
echo
echo "To return to development mode:"
echo "  sudo arcade-dev-mode"
echo "  sudo reboot"
