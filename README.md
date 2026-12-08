# Redwing GNOME theme

Light and dark GNOME theme in the colours of the [Redwing](https://github.com/igorbannicov/redwing) DAW and its plugins:
square controls with soft gradients, one orange accent, switches green when on and red when off.

![light](screenshots/light.png)
![dark](screenshots/dark.png)

Covers GTK4 / libadwaita, GTK3 and GNOME Shell. Made and tried on Ubuntu 26.04 (GNOME 50); the Shell part builds on
Ubuntu's Yaru stylesheet, so other distributions need another `@import` in `src/shell.css`.

## Install

Needs Python 3, the User Themes extension (`gnome-shell-extensions`) and the Papirus icons (`papirus-icon-theme`).

    ./install.sh

It writes `~/.themes/Redwing` and `~/.themes/Redwing-Dark`, replaces `~/.config/gtk-4.0/gtk.css` (an existing one is
kept as `gtk.css.before-redwing`) and starts a small user service that follows the system light/dark switch.
Restart open applications to see it.

`./uninstall.sh` puts the previous GTK theme back.

## Icons

`build.py` repaints the Papirus folders of your system into `~/.local/share/icons/Redwing`: graphite, with a thin
red sheet. Everything else comes from Papirus. No icon files are kept in this repository.

## Limits

Apps that draw their own interface (browsers, Blender, Steam) are changed little or not at all.

## Development

Palettes are in `build.py`, styles in `src/`. `tools/screenshot.sh` renders both looks in a headless GNOME Shell
without touching your session.
