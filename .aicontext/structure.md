# SubReader Structure

## Folder Structure

```
SubReader/
├── src/
│   ├── main.py           # Entry point, CLI args, signal handling
│   ├── gui.py            # Tkinter GUI: file picker, display, dark theme
│   ├── text_handler.py   # File load + validation
│   ├── config.py         # YAML config + preferences
│   └── navigation.py     # Line navigation / hotkeys
├── tests/                # unittest suites (test_*.py)
├── config/config.yaml    # Default/user settings
├── docs/                 # Legacy planning docs (versions/, status.md, bugs.md)
├── assets/
├── run_subreader.py      # Direct launcher
├── subreader             # Shell launcher installed by install.sh
├── install.sh / uninstall.sh
├── setup.py
└── requirements.txt
```

## Commands

### Build & Test

```bash
pip install -r requirements.txt           # Install deps
python3 -m unittest discover tests -v     # All tests
python3 -m unittest tests.test_gui -v     # Single test module
```

### Development

```bash
python3 run_subreader.py   # Run app
python3 -m src.main        # Run as module
```

## Environment Setup

No environment variables.

## Testing

| Type | Full | Affected |
|------|------|----------|
| unit | python3 -m unittest discover tests -v | python3 -m unittest {files} -v |

## Key Directories

| Directory | Purpose |
|-----------|---------|
| src/ | Application source |
| tests/ | unittest suites |
| config/ | YAML configuration |
| docs/ | Legacy docs and version plans |

---

Last Updated: December 4, 2026
