"""
Native Linux file chooser: tries zenity, then kdialog, then falls back to Tk.
"""
import logging
import os
import shutil
import subprocess
from tkinter import filedialog

logger = logging.getLogger(__name__)

DIALOG_TITLE = "Select Text File"
CANCEL_EXIT_CODE = 1


def ask_open_filename(initial_dir, parent=None):
    """
    Ask the user to pick a text file using the best available dialog.

    Args:
        initial_dir (str): Folder the dialog opens in
        parent: Tk widget that owns the Tk fallback dialog

    Returns:
        str | None: Selected file path, or None if the user cancelled
    """
    for build_command in (_zenity_command, _kdialog_command):
        command = build_command(initial_dir)
        if command is None:
            continue

        tool = os.path.basename(command[0])
        try:
            result = subprocess.run(command, capture_output=True, text=True)
        except OSError:
            logger.warning("Cannot run %s file dialog", tool, exc_info=True)
            continue

        if result.returncode == CANCEL_EXIT_CODE:
            logger.info("File dialog (%s) cancelled", tool)
            return None

        selected_path = result.stdout.rstrip('\n')
        if result.returncode == 0 and selected_path:
            logger.info("File dialog (%s) selected %s", tool, selected_path)
            return selected_path

        logger.warning("%s file dialog failed (exit %s): %s",
                       tool, result.returncode, result.stderr.strip()[-500:])

    logger.info("Using Tk file dialog")
    return _ask_with_tk(initial_dir, parent)


def _zenity_command(initial_dir):
    """Build the zenity command, or None if zenity is not installed."""
    executable = shutil.which('zenity')
    if executable is None:
        return None

    return [
        executable,
        '--file-selection',
        f'--title={DIALOG_TITLE}',
        f'--filename={os.path.join(initial_dir, "")}',
        '--file-filter=Text files (*.txt) | *.txt',
        '--file-filter=All files | *',
    ]


def _kdialog_command(initial_dir):
    """Build the kdialog command, or None if kdialog is not installed."""
    executable = shutil.which('kdialog')
    if executable is None:
        return None

    return [
        executable,
        '--title', DIALOG_TITLE,
        '--getopenfilename', initial_dir,
        '*.txt|Text files (*.txt)\n*|All files',
    ]


def _ask_with_tk(initial_dir, parent):
    """Open Tk's built-in file dialog; return None on cancel."""
    selected_path = filedialog.askopenfilename(
        parent=parent,
        title=DIALOG_TITLE,
        initialdir=initial_dir,
        filetypes=[("Text files", "*.txt"), ("All files", "*")],
    )
    return selected_path or None
