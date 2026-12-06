# Task Context: 1.4.0 — Native Linux File Dialog

## Codebase Patterns

- [Step 4] src/app_logging.py — handlers attach to the root logger, so module loggers (`gui`/`src.gui`, `config`, `file_dialog`) all reach the file; tests restore root handlers + `sys.excepthook` + `faulthandler` in cleanup
- [Step 4] src/gui.py — `check_signals` (100 ms `after` loop) is the watchdog heartbeat; watchdog started in `run()`, stopped in `on_closing()`

- [Step 1] src/file_dialog.py — `ask_open_filename(initial_dir, parent)` returns the path or None; tests patch `file_dialog.shutil.which`, `file_dialog.subprocess.run`, `file_dialog.filedialog.askopenfilename`

- [Step 0] src/gui.py:241 — `browse_file()` calls `filedialog.askopenfilename(title="Select Text File", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])` and sets `self.file_path_var` only if a path was returned
- [Step 0] src/gui.py:628,641 — last file path lives at `self.user_preferences['files']['last_file_path']` (saved after a successful load, restored into `file_path_var` at startup)
- [Step 0] src/text_handler.py:39 — `.txt` extension is enforced on load; dialog filter is advisory only
- [Step 0] src/gui.py:8-12 — modules import with `try: from .x import ... except ImportError: from x import ...`; tests import via `sys.path` with `src/` added (tests/test_gui.py:14), so patch targets are `gui.*`, not `src.gui.*`
- [Step 0] tests/test_gui.py:121,142 — browse tests patch `tkinter.filedialog.askopenfilename`; they must change once `browse_file` goes through the new module
- [Step 0] tests/gui_test_support.py — `setUpModule` helpers isolate `XDG_CONFIG_HOME` in a temp dir and stub `ttk.Style`; `make_config_mock()` returns real default preferences

## Gotchas

- [Step 4] `<Configure>` save is debounced via `root.after(500)`; tests with a Mock root must invoke the scheduled callback (`mock_root.after.call_args`) to trigger the save

- [Step 2] tests/test_gui.py browse tests now patch `gui.ask_open_filename`; start-folder tests mutate `gui.user_preferences['files']` directly (real Config, temp XDG dir)

- [Step 1] Tk's `askopenfilename` returns `''` or `()` on cancel — normalized to None

- [Step 0] `zenity` writes GTK warnings to stderr even on success — ignore stderr, judge by exit code and stdout
- [Step 0] `zenity`/`kdialog` exit code 1 = user cancelled; stdout path ends with a newline (strip it)
- [Step 0] `zenity --filename=<dir>/` needs a trailing slash to open *in* the folder; filter syntax `--file-filter="Text files | *.txt"`. `kdialog --getopenfilename <dir> "*.txt|Text files\n*|All files"`
- [Step 0] Dev machine: XFCE, `zenity` installed at /usr/bin/zenity, no `kdialog`

## Decision Overrides

## Notes
