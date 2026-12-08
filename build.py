#!/usr/bin/env python3
"""Fill the CSS templates in src/ with the Redwing palettes and write them to the home folder."""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
HOME = Path.home()

# From Redwing's Source/Ui/Theme.cpp
COMMON = {"accent": "#ff7a2e", "accent_top": "#ff8a45", "accent_bottom": "#ef6f26",
          "green": "#5fcf6a", "red": "#e5484d", "amber": "#ffb020"}
LIGHT = {"frame_top": "#e4e9f2", "frame_bottom": "#cdd5e3", "body_top": "#f2f5fa", "body_bottom": "#dbe1ec",
         "card_top": "#fcfdff", "card_bottom": "#e7ebf3", "ink": "#2a3140", "ink_dim": "#687287",
         "groove": "#bcc4d3", "screen_top": "#dfe5ef", "screen_bottom": "#f2f5fa", "edge": "#ffffff"}
DARK = {"frame_top": "#3a3a3a", "frame_bottom": "#323232", "body_top": "#2d2d2d", "body_bottom": "#272727",
        "card_top": "#434343", "card_bottom": "#393939", "ink": "#e2e2e2", "ink_dim": "#a2a2a2",
        "groove": "#5b5b5b", "screen_top": "#1d1d1d", "screen_bottom": "#2a2a2a", "edge": "#4a4a4a"}


def fill(name, values):
    return re.sub(r"@(\w+)@", lambda m: values[m[1]], (SRC / name).read_text())


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


for theme, palette, gtk3_base, shell_base in (
        ("Redwing", LIGHT, "gtk-contained.css", "gnome-shell.css"),
        ("Redwing-Dark", DARK, "gtk-contained-dark.css", "gnome-shell-dark.css")):
    values = {**COMMON, **palette, "gtk3_base": gtk3_base, "shell_base": shell_base}
    root = HOME / ".themes" / theme
    write(root / "index.theme", f"[Desktop Entry]\nType=X-GNOME-Metatheme\nName={theme}\n\n"
                                f"[X-GNOME-Metatheme]\nGtkTheme={theme}\n")
    write(root / "gtk-3.0/gtk.css", fill("gtk3.css", values))
    write(root / "gnome-shell/gnome-shell.css", fill("shell.css", values))


# GTK4 has one user stylesheet for both looks: the variables switch with the system colour scheme
def variables(palette):
    return "".join(f"  --rw-{k.replace('_', '-')}: {v};\n" for k, v in {**COMMON, **palette}.items())


write(HOME / ".config/gtk-4.0/gtk.css",
      fill("gtk4.css", {"light": variables(LIGHT), "dark": variables(DARK)}))


# Icons: the red Papirus folders repainted in graphite, with the logo red left only on the sheet peeking out
PAPIRUS = Path("/usr/share/icons/Papirus")
# back, front, sheet, emblem
FOLDER = {"#bf4b4b": "#2c2d33", "#e25252": "#585a64", "#e4e4e4": "#d83020", "#4f1d1d": "#f0ebe3"}


def icons():
    root = HOME / ".local/share/icons/Redwing"
    sizes = (16, 22, 24, 32, 48, 64)
    for size in sizes:
        places = PAPIRUS / f"{size}x{size}/places"
        for icon in places.glob("*.svg"):
            # every name that ends up at a blue (default) folder, aliases included
            real = icon.resolve().name
            if not re.search(r"-blue[-.]", real):
                continue
            svg = (places / real.replace("-blue", "-red")).read_text()
            if real.startswith("user-blue-desktop"):
                svg = svg.replace("#e4e4e4", "#f0ebe3")
            svg = re.sub("|".join(FOLDER), lambda m: FOLDER[m[0]], svg)
            write(root / f"{size}x{size}/places" / icon.name, svg)
        # the purple "network" globe in the same graphite
        if size > 16:
            write(root / f"{size}x{size}/places/network-workgroup.svg",
                  (places / "network-workgroup.svg").read_text().replace("#a041cf", FOLDER["#e25252"]))
    dirs = [f"{s}x{s}/places" for s in sizes]
    write(root / "index.theme", "[Icon Theme]\nName=Redwing\nInherits=Papirus,breeze,hicolor\n"
          f"Directories={','.join(dirs)}\n" +
          "".join(f"\n[{d}]\nSize={s}\nContext=Places\nType=Fixed\n" if s < 64 else
                  f"\n[{d}]\nSize={s}\nMinSize=64\nMaxSize=512\nContext=Places\nType=Scalable\n"
                  for d, s in zip(dirs, sizes)))


icons()
