# SubReader

## Overview

Linux desktop GUI that opens a `.txt` file and shows it one line at a time (teleprompter / subtitle-style reader). Navigation via hotkeys; appearance via `config/config.yaml`.

## Technology Stack

| Category | Technology |
|----------|------------|
| Language | Python 3.8+ |
| GUI | Tkinter (`ttk`, `filedialog`, `messagebox`) |
| Config | PyYAML (`config/config.yaml`) |
| Testing | `unittest` |
| Packaging | `setup.py`, `install.sh` launcher |

No database, cache, queue, or external services.

## Project Type

### Desktop GUI Application
- Entry point: `src/main.py` (`run_subreader.py`, `subreader` launcher)
- Distribution: `install.sh` copies `subreader` launcher to `~/bin`

## Key Features

- File selection via file dialog, then validation (`.txt`, UTF-8, ≤5MB)
- Single-line text display that adapts to screen size
- Hotkey line navigation
- YAML-configurable colors, font, window, hotkeys
- Remembers last opened file path

## Architecture

```
main.py ──> gui.py (SubReaderGUI) ──> text_handler.py (load/validate file)
                    │                └─> config.py (YAML config + preferences)
                    └─> navigation.py (hotkeys / line index)
```

## Legacy Docs

`docs/versions/*.md`, `docs/status.md`, `docs/bugs.md` are the pre-AIContext planning system. New work goes in `.aicontext/tasks/`.

## Project-Specific Safety Rules

**NEVER run without explicit permission:**
- `./install.sh` / `./uninstall.sh` — modify `~/bin` and `~/.bashrc`
- `pip install --break-system-packages` — touches system Python

**ALWAYS verify before:**
- Editing `config/config.yaml` outside config-related tasks — holds user's local settings

---

For commands and folder structure, see `structure.md`.
