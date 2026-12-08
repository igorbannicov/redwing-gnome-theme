#!/bin/sh
systemctl --user disable --now redwing-theme.service
rm -f "$HOME/.config/systemd/user/redwing-theme.service" "$HOME/.local/bin/redwing-theme-switch"
systemctl --user daemon-reload
dconf reset /org/gnome/shell/extensions/user-theme/name
css="$HOME/.config/gtk-4.0/gtk.css"
rm -f "$css"
[ -e "$css.before-redwing" ] && mv "$css.before-redwing" "$css"
state="$HOME/.local/state/redwing-theme"
[ -e "$state" ] && gsettings set org.gnome.desktop.interface gtk-theme "$(tr -d "'" < "$state")" && rm "$state"
[ -e "$state-icons" ] && gsettings set org.gnome.desktop.interface icon-theme "$(tr -d "'" < "$state-icons")" && rm "$state-icons"
rm -rf "$HOME/.themes/Redwing" "$HOME/.themes/Redwing-Dark" "$HOME/.local/share/icons/Redwing"
