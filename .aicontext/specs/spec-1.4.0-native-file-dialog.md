# Spec: Native Linux File Dialog

## Problem

### Non-native file picker
"Browse..." opens Tk's built-in file dialog. On Linux it is drawn by Tk itself: no sidebar, bookmarks, or "Recent", and it does not match the desktop look that other apps use. It also always opens in the current working directory, so the user navigates back to their files every time.

### No diagnostics for freezes and crashes
The app sometimes freezes. There is no log file, errors are silently swallowed, and crashes or hangs leave no trace, so they can't be investigated. Window geometry is also written to disk on every resize event, which is a freeze suspect.

## Solution

### Non-native file picker
Open the desktop's native file chooser by running an installed dialog tool (`zenity`, then `kdialog`) and reading the selected path. If no tool is available or it fails, fall back to the existing Tk dialog. The dialog starts in the folder of the last opened file.

### No diagnostics for freezes and crashes
Write a rotating log file in the XDG state folder using the standard `logging` module, capture crashes and Tk callback errors, and run a watchdog that dumps all thread stacks when the UI stops responding. Save window geometry only after resizing settles.

## Requirements

### Native dialog selection
- [x] "Browse..." opens the `zenity` file chooser when `zenity` is installed
- [x] When `zenity` is unavailable, `kdialog` is used if installed
- [x] When neither tool is installed, the Tk file dialog is used
- [x] If the native tool errors (anything other than the user cancelling), the Tk file dialog opens instead, without an error message
- [x] Cancelling the dialog leaves the current file path unchanged

*Implemented by: [1.4.0-native-file-dialog](../tasks/1.4.0-native-file-dialog.md)*

### Dialog behavior
- [x] The dialog opens in the folder of the last opened file; if there is none or it no longer exists, it opens in the user's home folder
- [x] The dialog offers a "Text files (*.txt)" filter and an "All files" filter
- [x] The main window waits while the dialog is open (modal, blocking)

*Implemented by: [1.4.0-native-file-dialog](../tasks/1.4.0-native-file-dialog.md)*

### Diagnostics
- [x] Application events and errors are written to a rotating log file at `$XDG_STATE_HOME/subreader/subreader.log` (default `~/.local/state/subreader/`)
- [x] Unhandled exceptions, Tk callback errors, and native crashes are recorded in the log with tracebacks
- [x] When the UI stops responding for more than 5 seconds, the stack traces of all threads are written to the log
- [x] Errors that are handled gracefully are still recorded in the log
- [x] Window geometry is saved once resizing settles, not on every resize event
- [x] If the log folder cannot be created, the app still runs

*Implemented by: [1.4.0-native-file-dialog](../tasks/1.4.0-native-file-dialog.md)*

## Decisions

### Interview Summary

#### Dimensions covered
- Dialog backend
- Backend selection order
- Start folder
- UI blocking behaviour
- User configuration
- Failure handling
- File type scope
- Preconditions

#### Decisions
- Dialog backend → use a native Linux dialog by running `zenity` or `kdialog` as a separate process, with Tk's `filedialog` as the fallback — matches the dialog other apps use, with no new Python dependency (considered: xdg-desktop-portal over D-Bus, PyGObject `Gtk.FileChooserNative`)
- Backend selection order → `zenity` first, then `kdialog`, then Tk, whatever the desktop — user doesn't use KDE (considered: preferring kdialog when on KDE)
- Start folder → the folder of the last opened file from preferences; home folder if there is none — saves navigating back each time
- UI blocking → blocking call; the main window waits until the dialog closes — KISS, behaves like a modal dialog (considered: background thread)
- User configuration → no config option; the backend is chosen automatically — YAGNI (considered: `dialog.backend` config option)
- Failure handling → Cancel leaves the path unchanged; any other tool error quietly falls back to the Tk dialog — the user always gets a working picker (considered: showing an error message)
- File type scope → `.txt` only; filter stays "Text files (*.txt)" + "All files" — subtitle support not wanted now
- Preconditions → commit the uncommitted 1.3.0 work (preferences, `last_file_path`) before this feature starts — keeps the diffs separate

#### Open items
- Commit the 1.3.0 work (`/commit`) before execution

#### Out of scope
- `.srt`/`.vtt` subtitle parsing
- xdg-desktop-portal / PyGObject dialogs
- Config option to choose the dialog backend
- Keeping the window responsive while the dialog is open

### Diagnostics approach
Standard `logging` with a rotating file (~1 MB × 3) in the XDG state folder; native crashes (faulthandler) go to a separate `crash.log` in the same folder; crash capture via `sys.excepthook`, Tk `report_callback_exception`, and `faulthandler`; freeze watchdog thread using the existing 100 ms `check_signals` tick as heartbeat (5 s threshold). No new dependencies. Window-geometry save debounced (~500 ms) because saving on every `<Configure>` event is a freeze suspect. Added to this task at the user's request (Q30, Q31).

## User Stories

- As a SubReader user on Linux, I want "Browse..." to open my desktop's normal file chooser so that I can use my bookmarks and recent folders.

## Non-Goals

- Reading `.srt`/`.vtt` subtitle files
- xdg-desktop-portal or PyGObject integration
- A config option to pick the dialog backend
- Keeping the main window responsive while the dialog is open

## Tasks

- [1.4.0-native-file-dialog.md](../tasks/1.4.0-native-file-dialog.md) — Native zenity/kdialog file chooser with Tk fallback; logging and freeze diagnostics
