# Keyboard Command Center

**The stupid-easy, plug-and-play toolkit for keyboard enthusiasts.**

Two tools. One launcher. Double-click and go.

---

## What's Inside

| Tool | What It Does |
|------|-------------|
| **Keyboard Toolkit** | Browse 45 keyboard dev tools (QMK, VIA, Kanata, KiCad, etc.). Search by category. Launch websites. Copy install commands. |
| **Cocoon** | An ADHD-safe calm space. Quick 5-minute tasks. STOP Garden for overwhelm. A quiet place to breathe. |

---

## How to Launch

**It's one file. Double-click it.**

| OS | What to Double-Click |
|----|---------------------|
| **Mac** | `launch-mac.command` |
| **Windows** | `launch-windows.bat` |
| **Linux** | `launch-linux.sh` |

Or from terminal:
```bash
python launcher.py
```

That's it. No install. No pip. No setup.

---

## What You'll See

A beautiful, dark-themed launcher with two big cards:

```
+----------------------------------------+
|    Keyboard Command Center             |
|                                        |
|  +----------------+  +----------------+|
|  |   Keyboard     |  |    Cocoon      ||
|  |   Toolkit      |  |                ||
|  |                |  |   ADHD-safe    ||
|  |  45 tools      |  |   calm space   ||
|  |  for keyboard  |  |                ||
|  |  programming   |  |  Spark tasks   ||
|  |                |  |  STOP Garden   ||
|  |  [ LAUNCH ]    |  |  [ LAUNCH ]    ||
|  +----------------+  +----------------+|
+----------------------------------------+
```

Click **LAUNCH** on either card. That's all.

---

## Keyboard Toolkit Features

- **45 curated tools** across 6 categories: Firmware, Layout, CAD/PCB, Remappers, Utilities, Keycaps
- **Search** — type to filter tools instantly
- **Categories** — click a category in the sidebar to filter
- **Open** — click to open the tool's website in your browser
- **Copy Install** — click to copy the install command to your clipboard
- **CLI mode** — `python keyboard_toolkit.py list` or `search qmk`

---

## Cocoon Features

- **Safe landing page** — no pressure, no tracking, no tasks to complete
- **Spark** — 5-minute micro tasks for when you need to start something small
- **STOP Garden** — visual calm-down space for overwhelm moments
- **Ambient animations** — smooth, gentle motion (no jarring transitions)

---

## File Structure

```
keyboard-command-center/
|
|-- launcher.py              # Main launcher (run this)
|-- keyboard_toolkit.py      # Keyboard Toolkit app
|-- cocoon/                  # Cocoon webapp
|   |-- index.html
|   +-- assets/
|       |-- index-xxx.js
|       +-- index-xxx.css
|
|-- launch-mac.command       # macOS launcher
|-- launch-windows.bat       # Windows launcher
|-- launch-linux.sh          # Linux launcher
|-- README.md                # This file
```

---

## Requirements

- **Python 3.7+** (comes pre-installed on macOS and most Linux)
- **Tkinter** (comes with Python)
- That's it. Zero external dependencies.

---

## Keyboard Shortcuts

Inside Keyboard Toolkit:
- `Ctrl+F` — Focus search box
- `Escape` — Clear search / deselect category

---

## FAQ

**Q: It says "Python not found"**
> Install Python from [python.org](https://python.org). Make sure to check "Add to PATH" on Windows.

**Q: The launcher opens but looks weird**
> Make sure you're using Python 3.7+. Check with `python --version`.

**Q: Can I use just the Toolkit without the launcher?**
> Yes! `python keyboard_toolkit.py` opens the toolkit directly.

**Q: Can I use Cocoon in my browser?**
> Yes! Cocoon is a webapp. You can open `cocoon/index.html` in any modern browser.

**Q: Is this free?**
> 100% free. Open source. No ads. No tracking.

---

Made with love for keyboard enthusiasts everywhere.
