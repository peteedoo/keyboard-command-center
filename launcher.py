#!/usr/bin/env python3
"""
Keyboard Command Center — Unified Launcher
Launches Keyboard Toolkit and Cocoon from a single iOS-style interface.
"""

import os
import sys
import subprocess
import threading
import webbrowser
import socket
import http.server
import socketserver
import time
import tkinter as tk
from tkinter import font as tkfont

# ── Paths ──────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TOOLKIT_PATH = os.path.join(BASE_DIR, "keyboard_toolkit.py")
COCOON_DIR = os.path.join(BASE_DIR, "cocoon")
COCOON_INDEX = os.path.join(COCOON_DIR, "index.html")

# ── Colors ─────────────────────────────────────────────────────────
BG_TOP = "#0f0f23"
BG_BOTTOM = "#1a1a2e"
CARD_BG = "#16213e"
CARD_BORDER = "#2d3561"
CARD_BORDER_HOVER = "#4a5290"
TEXT_WHITE = "#ffffff"
TEXT_MUTED = "#8892b0"
TEAL = "#64ffda"
PLUM = "#DDA0DD"
CORAL = "#FF6B6B"
CORAL_HOVER = "#FF8585"
VIOLET = "#7c3aed"
VIOLET_HOVER = "#9061f9"
STATUS_RED = "#FF4757"
STATUS_YELLOW = "#FFA502"
STATUS_GREEN = "#64ffda"
HEADER_ACCENT = "#5a6484"

# ── Fonts (fallback to defaults) ───────────────────────────────────
def safe_font(family, size, weight="normal"):
    try:
        return tkfont.Font(family=family, size=size, weight=weight)
    except Exception:
        return (family, size, weight)


# ── Helpers ────────────────────────────────────────────────────────
def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def file_exists(path):
    return os.path.exists(path)


# ── HTTP Server Thread ─────────────────────────────────────────────
class CocoonServer:
    def __init__(self):
        self.port = None
        self.server = None
        self.thread = None
        self.running = False

    def start(self, directory, port=None):
        if self.running:
            return self.port
        self.port = port or find_free_port()

        class Handler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=directory, **kwargs)

            def log_message(self, fmt, *args_):
                pass  # Suppress console output

        def serve():
            try:
                self.server = socketserver.TCPServer(("127.0.0.1", self.port), Handler)
                self.running = True
                self.server.serve_forever()
            except Exception:
                self.running = False

        self.thread = threading.Thread(target=serve, daemon=True)
        self.thread.start()
        # Give the server a moment to start
        time.sleep(0.3)
        return self.port

    def stop(self):
        if self.server:
            self.server.shutdown()
            self.running = False


# ── Global server instance ─────────────────────────────────────────
cocoon_server = CocoonServer()


# ── Custom Title Bar ───────────────────────────────────────────────
class CustomTitleBar(tk.Frame):
    def __init__(self, parent, title="Keyboard Command Center", on_close=None):
        super().__init__(parent, bg=CARD_BG, highlightthickness=0)
        self.on_close = on_close
        self._offset_x = 0
        self._offset_y = 0

        # Title label
        self.title_lbl = tk.Label(
            self,
            text=f"  ⚡  {title}",
            bg=CARD_BG,
            fg=TEXT_WHITE,
            font=safe_font("SF Pro Display", 13, "bold"),
        )
        self.title_lbl.pack(side=tk.LEFT, padx=(12, 0), pady=6)

        # Close button
        self.close_btn = tk.Label(
            self,
            text="  ✕  ",
            bg=CARD_BG,
            fg=STATUS_RED,
            font=safe_font("SF Pro Display", 14, "bold"),
            cursor="hand2",
        )
        self.close_btn.pack(side=tk.RIGHT, padx=(0, 8), pady=4)
        self.close_btn.bind("<Enter>", lambda e: self.close_btn.config(bg="#2a1a3e"))
        self.close_btn.bind("<Leave>", lambda e: self.close_btn.config(bg=CARD_BG))
        self.close_btn.bind("<Button-1>", lambda e: self._do_close())

        # Drag bindings
        self.bind("<Button-1>", self._on_press)
        self.bind("<B1-Motion>", self._on_drag)
        self.title_lbl.bind("<Button-1>", self._on_press)
        self.title_lbl.bind("<B1-Motion>", self._on_drag)

    def _on_press(self, event):
        self._offset_x = event.x_root - self.winfo_toplevel().winfo_x()
        self._offset_y = event.y_root - self.winfo_toplevel().winfo_y()

    def _on_drag(self, event):
        x = event.x_root - self._offset_x
        y = event.y_root - self._offset_y
        self.winfo_toplevel().geometry(f"+{x}+{y}")

    def _do_close(self):
        if self.on_close:
            self.on_close()
        self.winfo_toplevel().destroy()


# ── Status Dot Widget ──────────────────────────────────────────────
class StatusDot(tk.Canvas):
    def __init__(self, parent, size=12, color=STATUS_RED):
        super().__init__(parent, width=size, height=size, bg=CARD_BG, highlightthickness=0)
        self.size = size
        self.color = color
        self._pulse_dir = 1
        self._pulse_alpha = 1.0
        self._job = None
        self._draw()

    def _draw(self):
        self.delete("all")
        margin = 1
        s = self.size - 2 * margin
        # Outer glow
        glow = int(3 * self._pulse_alpha)
        for i in range(glow, 0, -1):
            alpha = int(40 * self._pulse_alpha * (i / glow))
            r = margin - i + s // 2
            color = self._blend(STATUS_GREEN if self.color == STATUS_GREEN else self.color, alpha)
            self.create_oval(
                margin + s // 2 - r, margin + s // 2 - r,
                margin + s // 2 + r, margin + s // 2 + r,
                fill=color, outline=""
            )
        # Main dot
        self.create_oval(
            margin, margin, margin + s, margin + s,
            fill=self.color, outline=""
        )

    def _blend(self, hex_color, alpha):
        r = int(hex_color[1:3], 16)
        g = int(hex_color[3:5], 16)
        b = int(hex_color[5:7], 16)
        return f"#{r:02x}{g:02x}{b:02x}"

    def set_color(self, color):
        self.color = color
        self._draw()

    def start_pulse(self):
        self._pulse()

    def _pulse(self):
        self._pulse_alpha += 0.03 * self._pulse_dir
        if self._pulse_alpha >= 1.0:
            self._pulse_alpha = 1.0
            self._pulse_dir = -1
        elif self._pulse_alpha <= 0.4:
            self._pulse_alpha = 0.4
            self._pulse_dir = 1
        self._draw()
        self._job = self.after(50, self._pulse)

    def stop_pulse(self):
        if self._job:
            self.after_cancel(self._job)
            self._job = None
        self._pulse_alpha = 1.0
        self._draw()


# ── Tool Card ──────────────────────────────────────────────────────
class ToolCard(tk.Frame):
    def __init__(
        self,
        parent,
        icon_text,
        title,
        subtitle,
        features,
        btn_text,
        btn_color,
        btn_hover_color,
        feature_color,
        on_launch,
        status_color=STATUS_RED,
    ):
        super().__init__(parent, width=360, height=420, bg=CARD_BG, highlightthickness=0)
        self.pack_propagate(False)
        self.on_launch = on_launch
        self.btn_color = btn_color
        self.btn_hover_color = btn_hover_color

        # Border canvas (for rounded border effect)
        self.border_canvas = tk.Canvas(
            self, width=360, height=420, bg=CARD_BG,
            highlightthickness=0, bd=0,
        )
        self.border_canvas.place(x=0, y=0)
        self._draw_border(CARD_BORDER)

        # Inner content frame
        self.content = tk.Frame(self.border_canvas, bg=CARD_BG, width=356, height=416)
        self.content.place(x=2, y=2)

        # Status dot (top-right)
        self.status_dot = StatusDot(self.content, size=10, color=status_color)
        self.status_dot.place(x=320, y=16)
        if status_color == STATUS_GREEN:
            self.status_dot.start_pulse()

        # Icon
        self.icon_lbl = tk.Label(
            self.content,
            text=icon_text,
            bg=CARD_BG,
            fg=TEXT_WHITE,
            font=("Apple Color Emoji", 60),
        )
        self.icon_lbl.place(x=144, y=30, anchor="n")

        # Title
        self.title_lbl = tk.Label(
            self.content,
            text=title,
            bg=CARD_BG,
            fg=TEXT_WHITE,
            font=safe_font("SF Pro Display", 22, "bold"),
        )
        self.title_lbl.place(x=178, y=110, anchor="n")

        # Subtitle
        self.sub_lbl = tk.Label(
            self.content,
            text=subtitle,
            bg=CARD_BG,
            fg=TEXT_MUTED,
            font=safe_font("SF Pro Text", 12),
        )
        self.sub_lbl.place(x=178, y=145, anchor="n")

        # Features
        self.features_lbl = tk.Label(
            self.content,
            text=features,
            bg=CARD_BG,
            fg=feature_color,
            font=safe_font("SF Mono", 11),
        )
        self.features_lbl.place(x=178, y=180, anchor="n")

        # Description text
        desc_text = {
            "Keyboard Toolkit": "Customize, program, and optimize\nyour mechanical keyboard with\nprofessional-grade tools.",
            "Cocoon": "A distraction-free calm space\nwith breathing exercises, task\nsparking, and sensory tools.",
        }.get(title, "")
        self.desc_lbl = tk.Label(
            self.content,
            text=desc_text,
            bg=CARD_BG,
            fg=TEXT_MUTED,
            font=safe_font("SF Pro Text", 11),
            justify=tk.CENTER,
        )
        self.desc_lbl.place(x=178, y=220, anchor="n")

        # Launch Button
        self.btn_frame = tk.Frame(self.content, bg=CARD_BG)
        self.btn_frame.place(x=178, y=360, anchor="n")

        self.launch_btn = tk.Label(
            self.btn_frame,
            text=btn_text,
            bg=btn_color,
            fg=TEXT_WHITE,
            font=safe_font("SF Pro Display", 15, "bold"),
            width=20,
            height=2,
            cursor="hand2",
        )
        self.launch_btn.pack()

        # Button rounding via canvas overlay
        self.btn_canvas = tk.Canvas(
            self.btn_frame, width=280, height=48,
            bg=btn_color, highlightthickness=0, bd=0,
        )
        self.btn_canvas.place(x=-140, y=-24)
        self.btn_canvas.create_rectangle(
            0, 0, 280, 48, fill=btn_color, outline="", tags="bg"
        )
        self.btn_canvas.bind("<Enter>", self._btn_enter)
        self.btn_canvas.bind("<Leave>", self._btn_leave)
        self.btn_canvas.bind("<Button-1>", self._btn_click)
        self.launch_btn.bind("<Enter>", self._btn_enter)
        self.launch_btn.bind("<Leave>", self._btn_leave)
        self.launch_btn.bind("<Button-1>", self._btn_click)

        # Hover bindings on entire card
        self.bind("<Enter>", self._card_enter)
        self.bind("<Leave>", self._card_leave)
        for child in [self.border_canvas, self.content]:
            child.bind("<Enter>", self._card_enter)
            child.bind("<Leave>", self._card_leave)

        self._hovered = False
        self._btn_hovered = False
        self._disabled = False

    def _draw_border(self, color):
        self.border_canvas.delete("border")
        r = 24  # corner radius
        w, h = 360, 420
        # Draw rounded rectangle
        points = [
            r, 0, w - r, 0,
            w, 0, w, r,
            w, r, w, h - r,
            w, h, w - r, h,
            w - r, h, r, h,
            0, h, 0, h - r,
            0, h - r, 0, r,
            0, 0, r, 0,
        ]
        self.border_canvas.create_polygon(
            points, fill=CARD_BG, outline=color, width=2, smooth=True, tags="border"
        )

    def _card_enter(self, event=None):
        if not self._hovered:
            self._hovered = True
            self._animate_border(CARD_BORDER, CARD_BORDER_HOVER, steps=8)

    def _card_leave(self, event=None):
        if self._hovered:
            self._hovered = False
            self._draw_border(CARD_BORDER)

    def _animate_border(self, start, end, steps):
        # Simple color transition - just switch for responsiveness
        self._draw_border(end if self._hovered else CARD_BORDER)

    def _btn_enter(self, event=None):
        self._btn_hovered = True
        self.launch_btn.config(bg=self.btn_hover_color)
        self.btn_canvas.itemconfig("bg", fill=self.btn_hover_color)
        self.btn_canvas.config(bg=self.btn_hover_color)

    def _btn_leave(self, event=None):
        self._btn_hovered = False
        self.launch_btn.config(bg=self.btn_color)
        self.btn_canvas.itemconfig("bg", fill=self.btn_color)
        self.btn_canvas.config(bg=self.btn_color)

    def _btn_click(self, event=None):
        if self._disabled:
            return
        self.launch_btn.config(text="OPENING...")
        self.after(200, lambda: self.launch_btn.config(text="LAUNCH"))
        if self.on_launch:
            self.on_launch()

    def set_disabled(self, disabled=True):
        self._disabled = disabled
        if disabled:
            self.launch_btn.config(bg="#333333", fg="#666666", cursor="")
            self.btn_canvas.itemconfig("bg", fill="#333333")
            self.btn_canvas.config(bg="#333333")
        else:
            self.launch_btn.config(bg=self.btn_color, fg=TEXT_WHITE, cursor="hand2")
            self.btn_canvas.itemconfig("bg", fill=self.btn_color)
            self.btn_canvas.config(bg=self.btn_color)

    def set_status(self, color):
        self.status_dot.set_color(color)
        if color == STATUS_GREEN:
            self.status_dot.start_pulse()
        else:
            self.status_dot.stop_pulse()


# ── Cocoon Window ──────────────────────────────────────────────────
class CocoonWindow:
    def __init__(self, url):
        self.url = url
        self.window = None

    def open(self):
        # Try tkinterweb first, then webview, then system browser
        self._try_tkinterweb()

    def _try_tkinterweb(self):
        try:
            import tkinterweb
            self._open_with_tkinterweb()
            return
        except ImportError:
            pass
        self._try_webview()

    def _try_webview(self):
        try:
            import webview
            self._open_with_webview()
            return
        except ImportError:
            pass
        self._open_with_browser()

    def _open_with_tkinterweb(self):
        self.window = tk.Toplevel()
        self.window.title("Cocoon — ADHD Safe Space")
        self.window.geometry("1100x750")
        self.window.configure(bg=BG_TOP)

        # Title bar
        title = CustomTitleBar(
            self.window,
            title="Cocoon — ADHD Safe Space",
            on_close=lambda: None,
        )
        title.pack(fill=tk.X)

        # Webview frame
        import tkinterweb
        frame = tkinterweb.HtmlFrame(self.window, messages_enabled=False)
        frame.pack(fill=tk.BOTH, expand=True)
        frame.load_website(self.url)

    def _open_with_webview(self):
        import webview
        threading.Thread(
            target=lambda: webview.create_window(
                "Cocoon — ADHD Safe Space",
                self.url,
                width=1100,
                height=750,
                background_color=BG_TOP,
            ),
            daemon=True,
        ).start()

    def _open_with_browser(self):
        webbrowser.open(self.url)


# ── Main Launcher ──────────────────────────────────────────────────
class KeyboardCommandCenter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Keyboard Command Center")
        self.root.geometry("900x650")
        self.root.configure(bg=BG_TOP)
        self.root.resizable(False, False)

        # Remove default title bar (platform-dependent)
        try:
            self.root.overrideredirect(True)
            has_custom_frame = True
        except Exception:
            has_custom_frame = False

        # Center window
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - 900) // 2
        y = (sh - 650) // 2
        self.root.geometry(f"900x650+{x}+{y}")

        # Main container
        self.container = tk.Frame(self.root, bg=BG_TOP, highlightthickness=0)
        self.container.pack(fill=tk.BOTH, expand=True)

        # Custom title bar
        if has_custom_frame:
            self.title_bar = CustomTitleBar(
                self.container,
                title="Keyboard Command Center",
                on_close=self._on_close,
            )
            self.title_bar.pack(fill=tk.X)

        # Canvas for gradient background
        self.canvas = tk.Canvas(
            self.container, width=900, height=620 if has_custom_frame else 650,
            bg=BG_TOP, highlightthickness=0, bd=0,
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Draw gradient
        self._draw_gradient()

        # Header
        self._draw_header()

        # Cards container
        self.cards_frame = tk.Frame(self.canvas, bg=BG_TOP)
        self.cards_frame.place(x=70, y=130)

        # Auto-detect files
        toolkit_ok = file_exists(TOOLKIT_PATH)
        cocoon_ok = file_exists(COCOON_INDEX)

        # ── Card 1: Keyboard Toolkit ──
        self.toolkit_card = ToolCard(
            self.cards_frame,
            icon_text="⌨️",
            title="Keyboard Toolkit",
            subtitle="45 tools for keyboard programming",
            features="QMK, VIA, Kanata, Karabiner...",
            btn_text="LAUNCH",
            btn_color=CORAL,
            btn_hover_color=CORAL_HOVER,
            feature_color=TEAL,
            on_launch=self._launch_toolkit,
            status_color=STATUS_GREEN if toolkit_ok else STATUS_RED,
        )
        self.toolkit_card.pack(side=tk.LEFT, padx=(0, 40))
        if not toolkit_ok:
            self.toolkit_card.set_disabled(True)

        # ── Card 2: Cocoon ──
        self.cocoon_card = ToolCard(
            self.cards_frame,
            icon_text="🌙",
            title="Cocoon",
            subtitle="ADHD-safe calm space",
            features="Spark tasks · STOP Garden · Breathe",
            btn_text="LAUNCH",
            btn_color=VIOLET,
            btn_hover_color=VIOLET_HOVER,
            feature_color=PLUM,
            on_launch=self._launch_cocoon,
            status_color=STATUS_GREEN if cocoon_ok else STATUS_RED,
        )
        self.cocoon_card.pack(side=tk.LEFT)
        if not cocoon_ok:
            self.cocoon_card.set_disabled(True)

        # Status bar
        self.status_var = tk.StringVar(value="Ready — Select a tool to launch")
        self.status_lbl = tk.Label(
            self.canvas,
            textvariable=self.status_var,
            bg=BG_TOP,
            fg=TEXT_MUTED,
            font=safe_font("SF Pro Text", 11),
        )
        self.status_lbl.place(x=450, y=580, anchor="center")

        # Version text
        self.version_lbl = tk.Label(
            self.canvas,
            text="v1.0 · Made with love",
            bg=BG_TOP,
            fg=HEADER_ACCENT,
            font=safe_font("SF Pro Text", 10),
        )
        self.version_lbl.place(x=860, y=600, anchor="ne")

        # Protocol
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _draw_gradient(self):
        """Draw a vertical gradient on the canvas."""
        height = 620
        for y in range(height):
            # Interpolate between BG_TOP and BG_BOTTOM
            ratio = y / height
            r = int(int(BG_TOP[1:3], 16) * (1 - ratio) + int(BG_BOTTOM[1:3], 16) * ratio)
            g = int(int(BG_TOP[3:5], 16) * (1 - ratio) + int(BG_BOTTOM[3:5], 16) * ratio)
            b = int(int(BG_TOP[5:7], 16) * (1 - ratio) + int(BG_BOTTOM[5:7], 16) * ratio)
            color = f"#{r:02x}{g:02x}{b:02x}"
            self.canvas.create_line(0, y, 900, y, fill=color, width=1)

    def _draw_header(self):
        """Draw the app header on the canvas."""
        # App title
        self.canvas.create_text(
            70, 50,
            text="⚡ Keyboard Command Center",
            fill=TEXT_WHITE,
            font=safe_font("SF Pro Display", 26, "bold"),
            anchor="w",
        )
        # Subtitle
        self.canvas.create_text(
            70, 85,
            text="Plug & play toolkit for keyboard enthusiasts",
            fill=TEXT_MUTED,
            font=safe_font("SF Pro Text", 13),
            anchor="w",
        )

    def _launch_toolkit(self):
        """Launch the Keyboard Toolkit as a subprocess."""
        if not file_exists(TOOLKIT_PATH):
            self.status_var.set("❌ keyboard_toolkit.py not found")
            return

        self.status_var.set("Opening Keyboard Toolkit...")
        try:
            # Use sys.executable to ensure same Python interpreter
            subprocess.Popen(
                [sys.executable, TOOLKIT_PATH, "--gui"],
                cwd=BASE_DIR,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            self.status_var.set("Keyboard Toolkit opened ✓")
            self.root.after(4000, lambda: self.status_var.set("Ready — Select a tool to launch"))
        except Exception as e:
            self.status_var.set(f"❌ Error: {e}")

    def _launch_cocoon(self):
        """Start Cocoon HTTP server and open webview."""
        if not file_exists(COCOON_INDEX):
            self.status_var.set("❌ cocoon/index.html not found")
            return

        self.status_var.set("Starting Cocoon server...")
        self.cocoon_card.set_status(STATUS_YELLOW)

        def start_and_open():
            try:
                port = cocoon_server.start(COCOON_DIR)
                url = f"http://127.0.0.1:{port}/"

                # Update UI from main thread
                self.root.after(0, lambda: self._cocoon_ready(url))
            except Exception as e:
                self.root.after(0, lambda: self.status_var.set(f"❌ Server error: {e}"))

        threading.Thread(target=start_and_open, daemon=True).start()

    def _cocoon_ready(self, url):
        self.cocoon_card.set_status(STATUS_GREEN)
        self.status_var.set(f"Cocoon ready at {url}")
        self.root.after(2000, lambda: self.status_var.set("Ready — Select a tool to launch"))

        # Open the window
        cw = CocoonWindow(url)
        cw.open()

    def _on_close(self):
        cocoon_server.stop()
        self.root.destroy()

    def run(self):
        self.root.mainloop()


# ── Entry Point ────────────────────────────────────────────────────
if __name__ == "__main__":
    app = KeyboardCommandCenter()
    app.run()
