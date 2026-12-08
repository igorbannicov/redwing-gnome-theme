#!/usr/bin/env python3
"""A window with the common widgets, for screenshots: demo.py 3|4"""
import sys
import gi

v = sys.argv[1]
gi.require_version("Gtk", f"{v}.0")
if v == "4":
    gi.require_version("Adw", "1")
    from gi.repository import Adw
from gi.repository import GLib, Gtk


def box(orient, *children):
    b = Gtk.Box(orientation=orient, spacing=10)
    for c in children:
        b.append(c) if v == "4" else b.pack_start(c, False, False, 0)
    return b


def build():
    h, vert = Gtk.Orientation.HORIZONTAL, Gtk.Orientation.VERTICAL
    on = Gtk.ToggleButton(label="Mixer")
    on.set_active(True)
    s1, s2 = Gtk.Switch(), Gtk.Switch()
    s1.set_active(True)
    scale = Gtk.Scale.new_with_range(h, 0, 100, 1)
    scale.set_value(65)
    scale.set_size_request(380, -1)
    bar = Gtk.ProgressBar()
    bar.set_fraction(0.4)
    entry = Gtk.Entry()
    entry.set_text("Redwing Demo")
    check = Gtk.CheckButton(label="Metronome")
    check.set_active(True)
    body = box(vert, box(h, Gtk.Button(label="Piano roll"), on, Gtk.Button(label="Routing")),
               box(h, s1, s2, check), scale, bar, entry, Gtk.Label(label=f"GTK {v}: Drums  -3.0 dB"))
    body.set_property("margin-start", 20)
    body.set_property("margin-top", 20)
    return body


if v == "4":
    def activate(app):
        win = Adw.ApplicationWindow(application=app, default_width=460, default_height=380)
        view = Adw.ToolbarView(content=build())
        view.add_top_bar(Adw.HeaderBar(title_widget=Gtk.Label(label="Redwing")))
        win.set_content(view)
        win.present()
    app = Adw.Application(application_id="dev.darkrooms.RedwingDemo4")
    app.connect("activate", activate)
    app.run()
else:
    win = Gtk.Window()
    bar = Gtk.HeaderBar(title="Redwing", show_close_button=True)
    win.set_titlebar(bar)
    win.set_default_size(460, 380)
    win.add(build())
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    Gtk.main()
