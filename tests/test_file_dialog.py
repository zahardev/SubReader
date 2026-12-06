"""
Tests for the native file dialog helper.
"""
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

import file_dialog
from file_dialog import ask_open_filename

START_DIR = '/home/user/texts'


def completed(returncode, stdout=''):
    """Build a fake subprocess result."""
    return subprocess.CompletedProcess(args=[], returncode=returncode, stdout=stdout, stderr='')


def which_only(*installed):
    """Fake shutil.which that finds only the given tools."""
    return lambda name: f'/usr/bin/{name}' if name in installed else None


class TestAskOpenFilename(unittest.TestCase):
    """Backend order, cancel, and fallback behaviour."""

    def setUp(self):
        which_patcher = patch('file_dialog.shutil.which')
        run_patcher = patch('file_dialog.subprocess.run')
        tk_patcher = patch('file_dialog.filedialog.askopenfilename', return_value='')
        self.mock_which = which_patcher.start()
        self.mock_run = run_patcher.start()
        self.mock_tk = tk_patcher.start()
        self.addCleanup(patch.stopall)

    def test_uses_zenity_when_installed(self):
        self.mock_which.side_effect = which_only('zenity', 'kdialog')
        self.mock_run.return_value = completed(0, '/home/user/texts/a.txt\n')

        self.assertEqual(ask_open_filename(START_DIR), '/home/user/texts/a.txt')
        self.assertEqual(self.mock_run.call_count, 1)
        self.assertEqual(self.mock_run.call_args[0][0][0], '/usr/bin/zenity')
        self.mock_tk.assert_not_called()

    def test_uses_kdialog_when_zenity_missing(self):
        self.mock_which.side_effect = which_only('kdialog')
        self.mock_run.return_value = completed(0, '/home/user/b.txt\n')

        self.assertEqual(ask_open_filename(START_DIR), '/home/user/b.txt')
        self.assertEqual(self.mock_run.call_args[0][0][0], '/usr/bin/kdialog')
        self.mock_tk.assert_not_called()

    def test_uses_tk_when_no_native_tool(self):
        self.mock_which.side_effect = which_only()
        self.mock_tk.return_value = '/home/user/c.txt'

        self.assertEqual(ask_open_filename(START_DIR, parent='root'), '/home/user/c.txt')
        self.mock_run.assert_not_called()
        kwargs = self.mock_tk.call_args.kwargs
        self.assertEqual(kwargs['initialdir'], START_DIR)
        self.assertEqual(kwargs['parent'], 'root')
        self.assertIn(("Text files", "*.txt"), kwargs['filetypes'])

    def test_cancel_returns_none_without_fallback(self):
        self.mock_which.side_effect = which_only('zenity', 'kdialog')
        self.mock_run.return_value = completed(1)

        self.assertIsNone(ask_open_filename(START_DIR))
        self.assertEqual(self.mock_run.call_count, 1)
        self.mock_tk.assert_not_called()

    def test_zenity_error_falls_back_to_tk(self):
        self.mock_which.side_effect = which_only('zenity')
        self.mock_run.return_value = completed(255)
        self.mock_tk.return_value = '/home/user/d.txt'

        self.assertEqual(ask_open_filename(START_DIR), '/home/user/d.txt')
        self.mock_tk.assert_called_once()

    def test_zenity_oserror_falls_back_to_tk(self):
        self.mock_which.side_effect = which_only('zenity')
        self.mock_run.side_effect = OSError('exec failed')

        ask_open_filename(START_DIR)
        self.mock_tk.assert_called_once()

    def test_zenity_error_tries_kdialog_next(self):
        self.mock_which.side_effect = which_only('zenity', 'kdialog')
        self.mock_run.side_effect = [completed(255), completed(0, '/home/user/e.txt\n')]

        self.assertEqual(ask_open_filename(START_DIR), '/home/user/e.txt')
        self.mock_tk.assert_not_called()

    def test_empty_output_on_success_falls_back(self):
        self.mock_which.side_effect = which_only('zenity')
        self.mock_run.return_value = completed(0, '\n')

        ask_open_filename(START_DIR)
        self.mock_tk.assert_called_once()

    def test_tk_cancel_returns_none(self):
        self.mock_which.side_effect = which_only()
        for cancelled_value in ('', ()):
            self.mock_tk.return_value = cancelled_value
            self.assertIsNone(ask_open_filename(START_DIR))

    def test_keeps_path_with_trailing_spaces(self):
        self.mock_which.side_effect = which_only('zenity')
        self.mock_run.return_value = completed(0, '/home/user/odd name .txt\n')

        self.assertEqual(ask_open_filename(START_DIR), '/home/user/odd name .txt')


class TestCommandBuilding(unittest.TestCase):
    """Arguments passed to the native tools."""

    @patch('file_dialog.shutil.which', side_effect=which_only('zenity'))
    def test_zenity_arguments(self, _):
        command = file_dialog._zenity_command(START_DIR)

        self.assertIn('--file-selection', command)
        self.assertIn('--filename=/home/user/texts/', command)
        self.assertIn('--file-filter=Text files (*.txt) | *.txt', command)
        self.assertIn('--file-filter=All files | *', command)

    @patch('file_dialog.shutil.which', side_effect=which_only('kdialog'))
    def test_kdialog_arguments(self, _):
        command = file_dialog._kdialog_command(START_DIR)

        start = command.index('--getopenfilename')
        self.assertEqual(command[start + 1], START_DIR)
        self.assertIn('*.txt|Text files (*.txt)', command[start + 2])

    @patch('file_dialog.shutil.which', return_value=None)
    def test_missing_tools_build_no_command(self, _):
        self.assertIsNone(file_dialog._zenity_command(START_DIR))
        self.assertIsNone(file_dialog._kdialog_command(START_DIR))


if __name__ == '__main__':
    unittest.main()
