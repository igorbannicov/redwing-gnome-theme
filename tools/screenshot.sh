#!/bin/sh
# Render both looks in a headless GNOME Shell with a throwaway HOME: tools/screenshot.sh [out-dir]
repo="$(cd "$(dirname "$0")/.." && pwd)"
out="$(realpath "${1:-$repo/screenshots}")"
mkdir -p "$out"
for scheme in light dark; do
    tmp="$(mktemp -d)"
    mkdir -m700 "$tmp/run"
    theme=Redwing
    [ $scheme = dark ] && theme=Redwing-Dark
    env -u WAYLAND_DISPLAY -u DISPLAY HOME="$tmp" XDG_RUNTIME_DIR="$tmp/run" XDG_CONFIG_HOME="$tmp/.config" \
        XDG_DATA_HOME="$tmp/.local/share" XDG_CACHE_HOME="$tmp/.cache" REPO="$repo" OUT="$out" SCHEME=$scheme THEME=$theme \
        dbus-run-session -- sh -c '
        python3 "$REPO/build.py"
        gsettings set org.gnome.desktop.interface color-scheme prefer-$SCHEME
        gsettings set org.gnome.desktop.interface gtk-theme $THEME
        gsettings set org.gnome.shell enabled-extensions "[\"user-theme@gnome-shell-extensions.gcampax.github.com\"]"
        gsettings set org.gnome.shell welcome-dialog-last-shown-version 999
        dconf write /org/gnome/shell/extensions/user-theme/name "\"$THEME\""
        gnome-shell --headless --unsafe-mode --mode=ubuntu --virtual-monitor 1000x640 --wayland-display redwing-shot >"$HOME/shell.log" 2>&1 &
        shell=$!
        sleep 6
        gdbus call --session -d org.gnome.Shell -o /org/gnome/Shell -m org.freedesktop.DBus.Properties.Set org.gnome.Shell OverviewActive "<false>" >/dev/null
        WAYLAND_DISPLAY=redwing-shot GDK_BACKEND=wayland python3 "$REPO/tools/demo.py" 4 & a=$!
        sleep 4
        shot() { gdbus call --session -d org.gnome.Shell.Screenshot -o /org/gnome/Shell/Screenshot -m org.gnome.Shell.Screenshot.Screenshot false false "$OUT/$1.png" >/dev/null; }
        shot $SCHEME-gtk4
        kill $a
        WAYLAND_DISPLAY=redwing-shot GDK_BACKEND=wayland python3 "$REPO/tools/demo.py" 3 & b=$!
        sleep 4
        shot $SCHEME-gtk3
        gdbus call --session -d org.gnome.Shell -o /org/gnome/Shell -m org.gnome.Shell.Eval "Main.panel.statusArea.dateMenu.menu.open()" >/dev/null
        sleep 2
        shot $SCHEME-menu
        kill $b $shell
        '
    sleep 1
    fusermount3 -uz "$tmp/run/doc" 2>/dev/null
    rm -rf "${tmp:?}"
done
