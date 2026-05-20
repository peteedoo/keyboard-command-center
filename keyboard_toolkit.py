#!/usr/bin/env python3
"""
Keyboard Command Center - A toolkit catalog for keyboard enthusiasts.
Dark-themed, iOS-like GUI + CLI. Single file, stdlib only.
"""

import sys, os, webbrowser, subprocess, argparse
import tkinter as tk
from tkinter import ttk, messagebox

# ── DATA ──────────────────────────────────────────────────────────────────

CATEGORIES = {
    "Firmware": {"color": "#FF6B6B", "icon": "🔧"},
    "Layout":   {"color": "#4ECDC4", "icon": "⌨️"},
    "CAD/PCB":  {"color": "#45B7D1", "icon": "📐"},
    "Remappers":{"color": "#96CEB4", "icon": "🔄"},
    "Utilities":{"color": "#FFEAA7", "icon": "🛠️"},
    "Keycaps":  {"color": "#DDA0DD", "icon": "💎"},
}

TOOLS = [
    # Firmware (11)
    {"name": "QMK Firmware", "category": "Firmware", "stars": "20.4k", "license": "GPL-2", "platform": "Cross-platform", "url": "https://qmk.fm", "description": "Most popular keyboard firmware. Supports 1000+ keyboards.", "install": "pip install qmk"},
    {"name": "ZMK Firmware", "category": "Firmware", "stars": "3.1k", "license": "MIT", "platform": "ARM", "url": "https://zmk.dev", "description": "Wireless-first keyboard firmware for BLE boards.", "install": "west init"},
    {"name": "VIAL", "category": "Firmware", "stars": "3.5k", "license": "GPL-2", "platform": "Cross-platform", "url": "https://get.vial.today", "description": "Real-time keymap editor. No flashing needed.", "install": "brew install vial"},
    {"name": "KMK Firmware", "category": "Firmware", "stars": "1.2k", "license": "MIT", "platform": "CircuitPython", "url": "https://github.com/KMKfw/kmk_firmware", "description": "Python-based keyboard firmware for RP2040.", "install": "circup install kmk"},
    {"name": "RMK", "category": "Firmware", "stars": "500", "license": "MIT", "platform": "Rust/ARM", "url": "https://github.com/haobogu/rmk", "description": "Rust keyboard firmware with wireless support.", "install": "cargo install rmk"},
    {"name": "QMK Toolbox", "category": "Firmware", "stars": "2.8k", "license": "MIT", "platform": "Win/Mac", "url": "https://github.com/qmk/qmk_toolbox", "description": "GUI flashing tool for QMK keyboards.", "install": "brew install qmk-toolbox"},
    {"name": "QMK Configurator", "category": "Firmware", "stars": "N/A", "license": "GPL-2", "platform": "Web", "url": "https://config.qmk.fm", "description": "Web-based keymap configurator for QMK.", "install": "Web app"},
    {"name": "VIA", "category": "Firmware", "stars": "N/A", "license": "GPL-2", "platform": "Web", "url": "https://usevia.app", "description": "Universal keymap editor for supported keyboards.", "install": "Web app"},
    {"name": "Keymap Drawer", "category": "Firmware", "stars": "800", "license": "MIT", "platform": "Web", "url": "https://keymap-drawer.streamlit.app", "description": "Visual keymap diagram generator from YAML.", "install": "pip install keymap-drawer"},
    {"name": "Keyberon", "category": "Firmware", "stars": "400", "license": "MIT", "platform": "Rust", "url": "https://github.com/TeXitoi/keyberon", "description": "Rust keyboard firmware library.", "install": "cargo add keyberon"},
    {"name": "PRK Firmware", "category": "Firmware", "stars": "350", "license": "MIT", "platform": "RP2040", "url": "https://github.com/picoruby/prk_firmware", "description": "Ruby-based keyboard firmware for RP2040.", "install": "pip install prk"},
    # Layout (5)
    {"name": "Keyboard Layout Editor", "category": "Layout", "stars": "3.2k", "license": "MIT", "platform": "Web", "url": "http://www.keyboard-layout-editor.com", "description": "Visual keyboard layout design tool.", "install": "Web app"},
    {"name": "KLE-NG", "category": "Layout", "stars": "200", "license": "MIT", "platform": "Web", "url": "https://github.com/ijprest/kle-ng", "description": "Next-gen Keyboard Layout Editor with 3D.", "install": "Web app"},
    {"name": "Ergogen", "category": "Layout", "stars": "1.5k", "license": "MIT", "platform": "CLI/Web", "url": "https://ergogen.xyz", "description": "Ergonomic keyboard generator from YAML specs.", "install": "npm install -g ergogen"},
    {"name": "KBFirmware", "category": "Layout", "stars": "N/A", "license": "MIT", "platform": "Web", "url": "https://kbfirmware.com", "description": "Online firmware builder for custom keyboards.", "install": "Web app"},
    {"name": "KeyFab", "category": "Layout", "stars": "150", "license": "MIT", "platform": "Web", "url": "https://github.com/KeyFab/keyfab", "description": "Interactive keycap layout visualizer.", "install": "Web app"},
    # CAD/PCB (10)
    {"name": "KiCad EDA", "category": "CAD/PCB", "stars": "N/A", "license": "GPL-3", "platform": "Cross-platform", "url": "https://www.kicad.org", "description": "Professional PCB design suite. Free and open source.", "install": "brew install kicad"},
    {"name": "kbplacer", "category": "CAD/PCB", "stars": "300", "license": "MIT", "platform": "KiCad Plugin", "url": "https://github.com/adamws/kicad-kbplacer", "description": "KiCad plugin for automatic key placement.", "install": "pip install kbplacer"},
    {"name": "marbastlib", "category": "CAD/PCB", "stars": "200", "license": "MIT", "platform": "KiCad", "url": "https://github.com/ebastler/marbastlib", "description": "KiCad symbol/footprint library for keyboards.", "install": "KiCad library"},
    {"name": "ai03 Plate Generator", "category": "CAD/PCB", "stars": "400", "license": "MIT", "platform": "Web", "url": "https://plate.ai03.com", "description": "Automatic keyboard plate SVG/DXF generator.", "install": "Web app"},
    {"name": "Hotswap PCB Generator", "category": "CAD/PCB", "stars": "150", "license": "MIT", "platform": "KiCad", "url": "https://github.com/50an6xy06r6n/hotswap_pcb_generator", "description": "Kicad hotswap socket PCB generator.", "install": "KiCad script"},
    {"name": "Flatboard", "category": "CAD/PCB", "stars": "100", "license": "MIT", "platform": "KiCad", "url": "https://github.com/keyboard-magpie/flatboard", "description": "Low-profile keyboard PCB generator.", "install": "KiCad project"},
    {"name": "Dactyl Keyboard", "category": "CAD/PCB", "stars": "2.5k", "license": "MIT", "platform": "OpenSCAD", "url": "https://github.com/adereth/dactyl-keyboard", "description": "Parametric ergonomic split keyboard generator.", "install": "OpenSCAD"},
    {"name": "keyboard-tools.xyz", "category": "CAD/PCB", "stars": "N/A", "license": "MIT", "platform": "Web", "url": "https://keyboard-tools.xyz", "description": "Collection of keyboard design utilities.", "install": "Web app"},
    {"name": "KLE PCB Generator", "category": "CAD/PCB", "stars": "200", "license": "MIT", "platform": "Web", "url": "https://github.com/gebogebogebo/KLE-PCB-for-KiCad", "description": "Convert KLE JSON to KiCad PCB layout.", "install": "Web app"},
    {"name": "Keyboard STL Generator", "category": "CAD/PCB", "stars": "150", "license": "MIT", "platform": "Web", "url": "https://github.com/keyboard-magpie/stl_generator", "description": "Generate 3D printable keyboard cases.", "install": "Web app"},
    # Remappers (8)
    {"name": "Kanata", "category": "Remappers", "stars": "7.4k", "license": "LGPL", "platform": "Cross-platform", "url": "https://github.com/jtroo/kanata", "description": "Cross-platform keyboard remapper with layers.", "install": "cargo install kanata"},
    {"name": "Karabiner-Elements", "category": "Remappers", "stars": "18.5k", "license": "BSD", "platform": "macOS", "url": "https://karabiner-elements.pqrs.org", "description": "Powerful macOS keyboard customizer.", "install": "brew install karabiner-elements"},
    {"name": "AutoHotkey", "category": "Remappers", "stars": "12.4k", "license": "GPL-2", "platform": "Windows", "url": "https://www.autohotkey.com", "description": "Windows automation and hotkey scripting.", "install": "choco install autohotkey"},
    {"name": "keyd", "category": "Remappers", "stars": "2.8k", "license": "MIT", "platform": "Linux", "url": "https://github.com/rvaiya/keyd", "description": "Linux key remapper with layers and macros.", "install": "yay -S keyd"},
    {"name": "Kmonad", "category": "Remappers", "stars": "3.2k", "license": "MIT", "platform": "Cross-platform", "url": "https://github.com/kmonad/kmonad", "description": "Advanced keyboard manager inspired by QMK.", "install": "stack install kmonad"},
    {"name": "GokuRakuJoudo", "category": "Remappers", "stars": "1.2k", "license": "MIT", "platform": "macOS", "url": "https://github.com/yqrashawn/GokuRakuJoudo", "description": "Karabiner config in Clojure/EDN format.", "install": "brew install yqrashawn/goku/goku"},
    {"name": "xremap", "category": "Remappers", "stars": "1.5k", "license": "MIT", "platform": "Linux", "url": "https://github.com/k0kubun/xremap", "description": "Dynamic key remapper for X11/Wayland.", "install": "cargo install xremap"},
    {"name": "SharpKeys", "category": "Remappers", "stars": "800", "license": "MIT", "platform": "Windows", "url": "https://github.com/randyrants/sharpkeys", "description": "Simple Windows registry key remapper.", "install": "choco install sharpkeys"},
    # Utilities (8)
    {"name": "MonkeyType", "category": "Utilities", "stars": "20.5k", "license": "GPL-3", "platform": "Web", "url": "https://monkeytype.com", "description": "Beautiful typing speed test with stats.", "install": "Web app"},
    {"name": "Keybr.com", "category": "Utilities", "stars": "N/A", "license": "MIT", "platform": "Web", "url": "https://www.keybr.com", "description": "Adaptive typing practice with analytics.", "install": "Web app"},
    {"name": "OpenRGB", "category": "Utilities", "stars": "4.1k", "license": "GPL-2", "platform": "Cross-platform", "url": "https://openrgb.org", "description": "Open source RGB lighting control.", "install": "brew install openrgb"},
    {"name": "Keyboard Simulator", "category": "Utilities", "stars": "500", "license": "MIT", "platform": "Web", "url": "https://www.keyboard-simulator.com", "description": "Visual keyboard switch sound simulator.", "install": "Web app"},
    {"name": "InputScope", "category": "Utilities", "stars": "300", "license": "MIT", "platform": "Web", "url": "https://inputscope.io", "description": "Analyze your typing patterns and habits.", "install": "Web app"},
    {"name": "Keyboard Inspector", "category": "Utilities", "stars": "200", "license": "MIT", "platform": "Web", "url": "https://keyboardinspector.com", "description": "Debug keyboard matrix and key events.", "install": "Web app"},
    {"name": "OSLTT", "category": "Utilities", "stars": "150", "license": "MIT", "platform": "Hardware", "url": "https://github.com/andreasKroepelin/OslTT", "description": "Open source latency testing tool.", "install": "Hardware required"},
    {"name": "keyboard-tester.com", "category": "Utilities", "stars": "N/A", "license": "N/A", "platform": "Web", "url": "https://keyboard-tester.com", "description": "Online dead key and ghosting tester.", "install": "Web app"},
    # Keycaps (3)
    {"name": "KeyV2", "category": "Keycaps", "stars": "1.7k", "license": "MIT", "platform": "OpenSCAD", "url": "https://github.com/rsheldiii/KeyV2", "description": "Parametric 3D printable keycap library.", "install": "OpenSCAD library"},
    {"name": "OpenCherry Font", "category": "Keycaps", "stars": "200", "license": "OFL", "platform": "Web", "url": "https://github.com/ATommy-tx/OpenCherry", "description": "Open source Cherry MX keycap font.", "install": "Font file"},
    {"name": "joric/keycaps", "category": "Keycaps", "stars": "350", "license": "MIT", "platform": "Web", "url": "https://github.com/joric/keycaps", "description": "Interactive keycap profile comparison.", "install": "Web app"},
]


# ── HELPERS ───────────────────────────────────────────────────────────────

def copy_to_clipboard(text):
    """Copy text to system clipboard."""
    try:
        if sys.platform == "darwin":
            subprocess.run(["pbcopy"], input=text.encode(), check=True)
        elif sys.platform == "win32":
            subprocess.run(["clip"], input=text.encode(), check=True)
        else:
            subprocess.run(["xclip", "-selection", "clipboard"], input=text.encode(), check=True)
        return True
    except Exception:
        try:
            import pyperclip
            pyperclip.copy(text)
            return True
        except Exception:
            return False


def category_count(cat):
    return sum(1 for t in TOOLS if t["category"] == cat)


# ── GUI ───────────────────────────────────────────────────────────────────

class KeyboardToolkitGUI:
    BG = "#1a1a2e"
    CARD_BG = "#16213e"
    SIDEBAR_BG = "#0f1629"
    ACCENT = "#e94560"
    TEXT = "#ffffff"
    TEXT_DIM = "#a0a0b8"
    HOVER_BG = "#1e2a4a"
    BADGE_BG = "#2d3561"

    def __init__(self, root):
        self.root = root
        self.root.title("Keyboard Toolkit")
        self.root.geometry("1200x800")
        self.root.configure(bg=self.BG)
        self.root.minsize(900, 600)
        self.current_filter = "All"
        self.search_query = ""
        self.card_frames = []
        self.cat_buttons = {}

        # ── Main layout ──
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        # Top bar
        self._build_topbar()
        # Sidebar
        self._build_sidebar()
        # Content area
        self._build_content()

        self.render_cards()

    # ── Top Bar ──
    def _build_topbar(self):
        bar = tk.Frame(self.root, bg=self.SIDEBAR_BG, height=56)
        bar.grid(row=0, column=0, columnspan=2, sticky="ew")
        bar.grid_propagate(False)

        title = tk.Label(bar, text="Keyboard Toolkit", font=("SF Pro Display", 20, "bold"),
                         bg=self.SIDEBAR_BG, fg=self.TEXT)
        title.pack(side=tk.LEFT, padx=(20, 0), pady=8)

        subtitle = tk.Label(bar, text="45 open-source tools", font=("SF Pro Display", 11),
                            bg=self.SIDEBAR_BG, fg=self.TEXT_DIM)
        subtitle.pack(side=tk.LEFT, padx=(10, 0), pady=8)

        # Search box
        search_frame = tk.Frame(bar, bg=self.CARD_BG, highlightbackground=self.BADGE_BG,
                                highlightthickness=1)
        search_frame.pack(side=tk.RIGHT, padx=(0, 20), pady=10)

        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self._on_search())
        search_entry = tk.Entry(search_frame, textvariable=self.search_var,
                                font=("SF Pro Display", 12), bg=self.CARD_BG, fg=self.TEXT,
                                insertbackground=self.TEXT, relief=tk.FLAT, width=28)
        search_entry.pack(side=tk.LEFT, padx=(10, 5), pady=5)

        search_icon = tk.Label(search_frame, text="🔍", font=("SF Pro Display", 12),
                               bg=self.CARD_BG, fg=self.TEXT_DIM)
        search_icon.pack(side=tk.RIGHT, padx=(0, 10))

    # ── Sidebar ──
    def _build_sidebar(self):
        sb = tk.Frame(self.root, bg=self.SIDEBAR_BG, width=200)
        sb.grid(row=1, column=0, sticky="ns")
        sb.grid_propagate(False)
        sb.grid_rowconfigure(len(CATEGORIES) + 2, weight=1)

        # "All" button
        self._make_cat_button(sb, 0, "All", "#e94560", "🎹", len(TOOLS))

        tk.Frame(sb, bg=self.BADGE_BG, height=1).grid(row=1, column=0, sticky="ew", padx=12, pady=8)

        for i, (cat, info) in enumerate(CATEGORIES.items(), start=2):
            self._make_cat_button(sb, i, cat, info["color"], info["icon"], category_count(cat))

    def _make_cat_button(self, parent, row, label, color, icon, count):
        btn = tk.Frame(parent, bg=self.SIDEBAR_BG, height=40, cursor="hand2")
        btn.grid(row=row, column=0, sticky="ew", padx=8, pady=2)
        btn.grid_columnconfigure(0, weight=1)

        # Click area
        hit = tk.Frame(btn, bg=self.SIDEBAR_BG, cursor="hand2")
        hit.pack(fill=tk.BOTH, expand=True, padx=4, pady=2)

        icon_lbl = tk.Label(hit, text=icon, font=("SF Pro Display", 14), bg=self.SIDEBAR_BG, fg=self.TEXT)
        icon_lbl.pack(side=tk.LEFT, padx=(8, 4))

        name_lbl = tk.Label(hit, text=label, font=("SF Pro Display", 12), bg=self.SIDEBAR_BG,
                            fg=self.TEXT, anchor="w")
        name_lbl.pack(side=tk.LEFT, padx=(0, 6))

        count_frame = tk.Frame(hit, bg=self.BADGE_BG, padx=6, pady=1)
        count_frame.pack(side=tk.RIGHT, padx=(0, 8))
        count_lbl = tk.Label(count_frame, text=str(count), font=("SF Pro Display", 10, "bold"),
                             bg=self.BADGE_BG, fg=color)
        count_lbl.pack()

        # Store reference
        self.cat_buttons[label] = {"frame": btn, "hit": hit, "icon": icon_lbl,
                                    "name": name_lbl, "color": color}

        # Bind click
        for w in (btn, hit, icon_lbl, name_lbl, count_frame, count_lbl):
            w.bind("<Button-1>", lambda e, l=label: self._select_category(l))
            w.bind("<Enter>", lambda e, h=hit, i=icon_lbl, n=name_lbl:
                   self._hover_cat(h, i, n, True))
            w.bind("<Leave>", lambda e, h=hit, i=icon_lbl, n=name_lbl:
                   self._hover_cat(h, i, n, False))

        if label == "All":
            self._set_active_cat(label)

    def _hover_cat(self, hit, icon, name, enter):
        bg = self.HOVER_BG if enter else self.SIDEBAR_BG
        hit.config(bg=bg)
        icon.config(bg=bg)
        name.config(bg=bg)

    def _select_category(self, cat):
        self.current_filter = cat
        self._set_active_cat(cat)
        self.render_cards()

    def _set_active_cat(self, cat):
        for label, widgets in self.cat_buttons.items():
            if label == cat:
                widgets["hit"].config(bg=self.HOVER_BG)
                widgets["icon"].config(bg=self.HOVER_BG)
                widgets["name"].config(bg=self.HOVER_BG, fg=widgets["color"])
            else:
                widgets["hit"].config(bg=self.SIDEBAR_BG)
                widgets["icon"].config(bg=self.SIDEBAR_BG)
                widgets["name"].config(bg=self.SIDEBAR_BG, fg=self.TEXT)

    def _on_search(self):
        self.search_query = self.search_var.get().lower().strip()
        self.render_cards()

    # ── Content Grid ──
    def _build_content(self):
        container = tk.Frame(self.root, bg=self.BG)
        container.grid(row=1, column=1, sticky="nsew", padx=16, pady=16)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(container, bg=self.BG, highlightthickness=0)
        self.canvas.grid(row=0, column=0, sticky="nsew")

        vscroll = tk.Scrollbar(container, orient=tk.VERTICAL, command=self.canvas.yview)
        vscroll.grid(row=0, column=1, sticky="ns")
        self.canvas.configure(yscrollcommand=vscroll.set)

        self.scroll_frame = tk.Frame(self.canvas, bg=self.BG)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")

        self.scroll_frame.bind("<Configure>", lambda e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self._on_canvas_resize)

        # Mousewheel
        self.canvas.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(
            int(-1 * (e.delta / 120)), "units"))

    def _on_canvas_resize(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    # ── Cards ──
    def render_cards(self):
        # Clear existing
        for card in self.card_frames:
            card.destroy()
        self.card_frames.clear()

        # Filter
        filtered = []
        for t in TOOLS:
            match_cat = (self.current_filter == "All" or t["category"] == self.current_filter)
            match_search = (not self.search_query or
                           self.search_query in t["name"].lower() or
                           self.search_query in t["description"].lower() or
                           self.search_query in t["category"].lower())
            if match_cat and match_search:
                filtered.append(t)

        if not filtered:
            msg = tk.Label(self.scroll_frame, text="No tools found.", font=("SF Pro Display", 16),
                           bg=self.BG, fg=self.TEXT_DIM)
            msg.pack(pady=40)
            self.card_frames.append(msg)
            return

        # Results count
        if self.search_query or self.current_filter != "All":
            count_lbl = tk.Label(self.scroll_frame, text=f"Showing {len(filtered)} of {len(TOOLS)} tools",
                                 font=("SF Pro Display", 11), bg=self.BG, fg=self.TEXT_DIM, anchor="w")
            count_lbl.pack(fill=tk.X, pady=(0, 8), padx=4)
            self.card_frames.append(count_lbl)

        # Grid: 3 columns
        row, col = 0, 0
        grid_frame = tk.Frame(self.scroll_frame, bg=self.BG)
        grid_frame.pack(fill=tk.BOTH, expand=True)
        self.card_frames.append(grid_frame)

        for tool in filtered:
            card = self._create_card(grid_frame, tool)
            card.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
            grid_frame.grid_rowconfigure(row, weight=1)
            grid_frame.grid_columnconfigure(col, weight=1)
            col += 1
            if col > 2:
                col = 0
                row += 1

        self.scroll_frame.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _create_card(self, parent, tool):
        cat_color = CATEGORIES.get(tool["category"], {}).get("color", "#888888")

        card = tk.Frame(parent, bg=self.CARD_BG, padx=14, pady=14)

        # Category stripe (top colored line)
        stripe = tk.Frame(card, bg=cat_color, height=3)
        stripe.pack(fill=tk.X, side=tk.TOP, padx=-14, pady=(-14, 8))

        # Name row
        name_row = tk.Frame(card, bg=self.CARD_BG)
        name_row.pack(fill=tk.X)

        name = tk.Label(name_row, text=tool["name"], font=("SF Pro Display", 14, "bold"),
                        bg=self.CARD_BG, fg=self.TEXT, anchor="w")
        name.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Stars badge
        if tool["stars"] != "N/A":
            stars_frame = tk.Frame(name_row, bg=self.BADGE_BG, padx=5, pady=1)
            stars_frame.pack(side=tk.RIGHT, padx=(4, 0))
            stars_lbl = tk.Label(stars_frame, text=f"⭐ {tool['stars']}", font=("SF Pro Display", 9),
                                 bg=self.BADGE_BG, fg="#ffd700")
            stars_lbl.pack()

        # Badges row
        badges = tk.Frame(card, bg=self.CARD_BG)
        badges.pack(fill=tk.X, pady=(6, 0))

        # License badge
        lic = tk.Frame(badges, bg=self.BADGE_BG, padx=5, pady=1)
        lic.pack(side=tk.LEFT)
        tk.Label(lic, text=tool["license"], font=("SF Pro Display", 9),
                 bg=self.BADGE_BG, fg=self.TEXT_DIM).pack()

        # Platform badge
        plat = tk.Frame(badges, bg=self.BADGE_BG, padx=5, pady=1)
        plat.pack(side=tk.LEFT, padx=(6, 0))
        tk.Label(plat, text=tool["platform"], font=("SF Pro Display", 9),
                 bg=self.BADGE_BG, fg=self.TEXT_DIM).pack()

        # Category badge
        cat_badge = tk.Frame(badges, bg=cat_color, padx=5, pady=1)
        cat_badge.pack(side=tk.LEFT, padx=(6, 0))
        tk.Label(cat_badge, text=tool["category"], font=("SF Pro Display", 9, "bold"),
                 bg=cat_color, fg=self.BG).pack()

        # Description
        desc = tk.Label(card, text=tool["description"], font=("SF Pro Display", 11),
                        bg=self.CARD_BG, fg=self.TEXT_DIM, wraplength=280, anchor="w", justify=tk.LEFT)
        desc.pack(fill=tk.X, pady=(8, 0))

        # URL
        url_lbl = tk.Label(card, text=tool["url"], font=("SF Pro Display", 9, "underline"),
                           bg=self.CARD_BG, fg="#5c8aff", cursor="hand2")
        url_lbl.pack(anchor="w", pady=(4, 0))
        url_lbl.bind("<Button-1>", lambda e, u=tool["url"]: webbrowser.open(u))

        # Buttons row
        btn_row = tk.Frame(card, bg=self.CARD_BG)
        btn_row.pack(fill=tk.X, pady=(10, 0))

        open_btn = tk.Label(btn_row, text="  Open  ", font=("SF Pro Display", 11, "bold"),
                            bg=cat_color, fg="white", cursor="hand2", padx=12, pady=4)
        open_btn.pack(side=tk.LEFT)
        open_btn.bind("<Button-1>", lambda e, u=tool["url"]: webbrowser.open(u))
        open_btn.bind("<Enter>", lambda e, b=open_btn: b.config(bg=self._lighten(cat_color)))
        open_btn.bind("<Leave>", lambda e, b=open_btn, c=cat_color: b.config(bg=c))

        copy_btn = tk.Label(btn_row, text="  Copy Install  ", font=("SF Pro Display", 11),
                            bg=self.BADGE_BG, fg=self.TEXT, cursor="hand2", padx=12, pady=4)
        copy_btn.pack(side=tk.LEFT, padx=(8, 0))
        copy_btn.bind("<Button-1>", lambda e, t=tool: self._copy_install(t))
        copy_btn.bind("<Enter>", lambda e, b=copy_btn: b.config(bg=self.HOVER_BG))
        copy_btn.bind("<Leave>", lambda e, b=copy_btn: b.config(bg=self.BADGE_BG))

        return card

    def _copy_install(self, tool):
        if copy_to_clipboard(tool["install"]):
            messagebox.showinfo("Copied!", f"Install command copied:\n{tool['install']}")
        else:
            messagebox.showwarning("Copy Failed", "Could not copy to clipboard.")

    def _lighten(self, hex_color, factor=1.3):
        r = min(255, int(int(hex_color[1:3], 16) * factor))
        g = min(255, int(int(hex_color[3:5], 16) * factor))
        b = min(255, int(int(hex_color[5:7], 16) * factor))
        return f"#{r:02x}{g:02x}{b:02x}"


# ── CLI ───────────────────────────────────────────────────────────────────

def cli_list():
    print(f"\n{'Name':<25} {'Category':<12} {'Stars':<8} {'Platform':<14} {'License':<8}")
    print("-" * 75)
    for t in TOOLS:
        print(f"{t['name']:<25} {t['category']:<12} {t['stars']:<8} {t['platform']:<14} {t['license']:<8}")
    print(f"\nTotal: {len(TOOLS)} tools in {len(CATEGORIES)} categories\n")


def cli_search(query):
    q = query.lower()
    results = [t for t in TOOLS if q in t["name"].lower() or q in t["description"].lower()
               or q in t["category"].lower()]
    if not results:
        print(f"No tools found for '{query}'.")
        return
    print(f"\nFound {len(results)} tool(s) matching '{query}':\n")
    for t in results:
        print(f"  {t['name']} [{t['category']}] - {t['description']}")
        print(f"    URL: {t['url']}  |  Install: {t['install']}\n")


def cli_category(name):
    results = [t for t in TOOLS if t["category"].lower() == name.lower()]
    if not results:
        print(f"Category '{name}' not found.")
        print(f"Available: {', '.join(CATEGORIES.keys())}")
        return
    print(f"\n{name} ({len(results)} tools):\n")
    for t in results:
        print(f"  {t['name']} - {t['description']}")
        print(f"    URL: {t['url']}  |  Stars: {t['stars']}\n")


def cli_open(name):
    for t in TOOLS:
        if t["name"].lower() == name.lower():
            print(f"Opening {t['name']}...")
            webbrowser.open(t["url"])
            return
    # Fuzzy match
    matches = [t for t in TOOLS if name.lower() in t["name"].lower()]
    if len(matches) == 1:
        print(f"Opening {matches[0]['name']}...")
        webbrowser.open(matches[0]["url"])
    elif len(matches) > 1:
        print(f"Multiple matches: {', '.join(m['name'] for m in matches)}")
    else:
        print(f"Tool '{name}' not found.")


# ── MAIN ──────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Keyboard Command Center")
    parser.add_argument("command", nargs="?", choices=["list", "search", "category", "open"],
                        help="CLI command")
    parser.add_argument("arg", nargs="?", help="Argument for search/category/open")
    parser.add_argument("--gui", action="store_true", help="Force GUI mode")
    args = parser.parse_args()

    # If no CLI command specified (or --gui), launch GUI
    if args.command is None or args.gui:
        root = tk.Tk()
        app = KeyboardToolkitGUI(root)
        root.mainloop()
        return

    # CLI mode
    if args.command == "list":
        cli_list()
    elif args.command == "search":
        if not args.arg:
            print("Usage: python keyboard_toolkit.py search <query>")
            return
        cli_search(args.arg)
    elif args.command == "category":
        if not args.arg:
            print("Usage: python keyboard_toolkit.py category <name>")
            return
        cli_category(args.arg)
    elif args.command == "open":
        if not args.arg:
            print("Usage: python keyboard_toolkit.py open <tool_name>")
            return
        cli_open(args.arg)


if __name__ == "__main__":
    main()
