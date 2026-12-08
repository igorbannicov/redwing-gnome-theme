#!/bin/sh
set -e
cd "$(dirname "$0")"
css="$HOME/.config/gtk-4.0/gtk.css"
if [ -e "$css" ] && ! grep -q "Redwing theme" "$css"; then
    mv "$css" "$css.before-redwing"
fi
# remember what was set, for uninstall.sh
state="$HOME/.local/state/redwing-theme"
[ -e "$state" ] || gsettings get org.gnome.desktop.interface gtk-theme > "$state"
[ -e "$state-icons" ] || gsettings get org.gnome.desktop.interface icon-theme > "$state-icons"
python3 build.py
gsettings set org.gnome.desktop.interface icon-theme Redwing
install -Dm755 tools/redwing-theme-switch "$HOME/.local/bin/redwing-theme-switch"
install -Dm644 tools/redwing-theme.service "$HOME/.config/systemd/user/redwing-theme.service"
gnome-extensions enable user-theme@gnome-shell-extensions.gcampax.github.com
systemctl --user daemon-reload
systemctl --user enable redwing-theme.service
systemctl --user restart redwing-theme.service
