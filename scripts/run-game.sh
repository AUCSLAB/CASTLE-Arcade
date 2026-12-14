#!/bin/bash


set -euo pipefail

# check arguments
if [[ $# -ne 1 ]]; then
    echo "Usage: run-game.sh GAME_DIRECTORY"
    exit 1
fi

# validate game directory
game=$(realpath "$1")

case "$game" in
    /opt/castle-arcade/games/*) ;;
    *)
        echo "Invalid game directory"
        exit 1
        ;;
esac

if [[ ! -f "$game/main.py" ]]; then
    echo "Game entrypoint not found"
    exit 1
fi

# permanent per-game save directory
save_root="/opt/castle-arcade/saves/$(id -un)"
save_dir="$save_root/$(basename "$game")"

umask 077
mkdir -p "$save_dir"

# locate display authentication
auth="${XAUTHORITY:-$HOME/.Xauthority}"

# launch game inside sandbox
exec /usr/bin/bwrap \
    --unshare-all \
    --die-with-parent \
    --new-session \
    --clearenv \
    --ro-bind /usr /usr \
    --ro-bind /lib /lib \
    --ro-bind /lib64 /lib64 \
    --ro-bind /etc/alternatives /etc/alternatives \
    --ro-bind /etc/ld.so.cache /etc/ld.so.cache \
    --proc /proc \
    --dev /dev \
    --tmpfs /tmp \
    --tmpfs /home \
    --dir /home/player \
    --ro-bind /tmp/.X11-unix /tmp/.X11-unix \
    --ro-bind "$auth" /tmp/.Xauthority \
    --bind "$save_dir" /save \
    --setenv ARCADE_SAVE_DIR /save \
    --ro-bind "$game" /game \
    --setenv DISPLAY "$DISPLAY" \
    --setenv XAUTHORITY /tmp/.Xauthority \
    --setenv HOME /home/player \
    --setenv PATH /usr/bin \
    --setenv LANG C.UTF-8 \
    --ro-bind "${XDG_RUNTIME_DIR}/pulse/native" /tmp/pulse-native \
    --setenv PULSE_SERVER unix:/tmp/pulse-native \
    --setenv SDL_AUDIODRIVER pulseaudio \
    --setenv SDL_RENDER_DRIVER software \
    --setenv LIBGL_ALWAYS_SOFTWARE 1 \
    --setenv SDL_FRAMEBUFFER_ACCELERATION 0 \
    --setenv SDL_VIDEO_X11_FORCE_EGL 0 \
    --setenv SDL_VIDEO_X11_XSHM 0 \
    --setenv PYTHONDONTWRITEBYTECODE 1 \
    --chdir /game \
    /usr/bin/python3 /game/main.py
