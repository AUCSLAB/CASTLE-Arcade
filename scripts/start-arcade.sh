#!/bin/bash

# configure the cabinet display
if xrandr --query | grep -q '^DP-3 connected'; then

    xrandr --output DP-3 --mode 1280x960 \
        --rotate left --primary --pos 0x0 ||
    xrandr --output DP-3 --auto --rotate left --primary

    # disable other monitor outputs
    while read -r output; do
        if [[ "$output" != "DP-3" ]]; then
            xrandr --output "$output" --off
        fi
    done < <(xrandr --query | awk '$2 == "connected" {print $1}')

else
    # fallback for replacement hardware
    output=$(xrandr --query | awk '$2 == "connected" {print $1; exit}')

    if [[ -n "$output" ]]; then
        xrandr --output "$output" --auto --primary
    fi
fi

# disable screen blanking and sleep
xset s off
xset -dpms
xset s noblank

# initialize audio
pulseaudio --start

# start lightweight window manager
openbox &

# restart launcher if it closes or crashes
while true; do
    /usr/bin/python3 -u /opt/castle-arcade/launcher.py
    sleep 2
done
