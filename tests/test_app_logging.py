"""
Tests for application logging, crash hooks, and the freeze watchdog.
"""
import faulthandler
import logging
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

import app_logging
from app_logging import FreezeWatchdog, setup_logging


class FakeClock:
    """Manually advanced monotonic clock."""

    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


class TestSetupLogging(unittest.TestCase):
    """Log file creation, fallback, and crash hooks."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        root_logger = logging.getLogger()
        self.original_handlers = list(root_logger.handlers)
        self.original_level = root_logger.level
        self.original_excepthook = sys.excepthook
        self.addCleanup(self._restore_logging)

    def _restore_logging(self):
        root_logger = logging.getLogger()
        for handler in list(root_logger.handlers):
            if handler not in self.original_handlers:
                root_logger.removeHandler(handler)
                handler.close()
        root_logger.setLevel(self.original_level)
        sys.excepthook = self.original_excepthook
        faulthandler.disable()
        if app_logging._crash_file is not None:
            app_logging._crash_file.close()
            app_logging._crash_file = None

    def test_writes_log_file_in_given_folder(self):
        log_dir = Path(self.temp_dir.name) / 'logs'

        log_path = setup_logging(log_dir)
        logging.getLogger('subreader.test').info("hello log")

        self.assertEqual(log_path, log_dir / 'subreader.log')
        self.assertIn("hello log", log_path.read_text(encoding='utf-8'))
        self.assertTrue((log_dir / 'crash.log').exists())

    def test_default_folder_follows_xdg_state_home(self):
        with patch.dict('os.environ', {'XDG_STATE_HOME': self.temp_dir.name}):
            self.assertEqual(app_logging.get_log_dir(), Path(self.temp_dir.name) / 'subreader')

    def test_falls_back_to_stderr_when_folder_cannot_be_created(self):
        blocker = Path(self.temp_dir.name) / 'not-a-folder'
        blocker.write_text('x')

        with patch('sys.stderr'):
            log_path = setup_logging(blocker / 'logs')

        self.assertIsNone(log_path)

    def test_installs_excepthook_that_logs_crashes(self):
        setup_logging(Path(self.temp_dir.name))
        self.assertIs(sys.excepthook, app_logging.log_unhandled_exception)

        with self.assertLogs('subreader', level='CRITICAL') as logs, \
                patch('sys.__excepthook__') as default_hook:
            try:
                raise RuntimeError("boom")
            except RuntimeError:
                sys.excepthook(*sys.exc_info())
        default_hook.assert_called_once()

        self.assertIn("boom", logs.output[0])

    def test_keyboard_interrupt_is_not_logged(self):
        with patch('sys.__excepthook__') as default_hook, \
                patch.object(app_logging.logger, 'critical') as mock_critical:
            app_logging.log_unhandled_exception(KeyboardInterrupt, KeyboardInterrupt(), None)
        default_hook.assert_called_once()
        mock_critical.assert_not_called()

    def test_tk_callback_exception_is_logged(self):
        with self.assertLogs('subreader', level='ERROR') as logs:
            try:
                raise ValueError("bad callback")
            except ValueError:
                app_logging.report_tk_callback_exception(*sys.exc_info())

        self.assertIn("bad callback", logs.output[0])


class TestFreezeWatchdog(unittest.TestCase):
    """Freeze detection with a fake clock."""

    def setUp(self):
        self.clock = FakeClock()
        self.watchdog = FreezeWatchdog(threshold=5.0, clock=self.clock)

    def test_no_report_while_ui_is_alive(self):
        for _ in range(10):
            self.clock.now += 1.0
            self.watchdog.beat()
            self.assertFalse(self.watchdog.check())

    def test_reports_stalled_ui_once_with_stacks(self):
        self.clock.now += 6.0

        with self.assertLogs('subreader', level='WARNING') as logs:
            self.assertTrue(self.watchdog.check())
        self.assertFalse(self.watchdog.check())

        self.assertIn("UI not responding for 6.0 s", logs.output[0])
        self.assertIn("MainThread", logs.output[0])

    def test_logs_recovery_and_rearms(self):
        self.clock.now += 6.0
        with self.assertLogs('subreader', level='WARNING'):
            self.watchdog.check()

        self.clock.now += 2.0
        with self.assertLogs('subreader', level='WARNING') as logs:
            self.watchdog.beat()
        self.assertIn("UI responsive again after 8.0 s", logs.output[0])

        self.clock.now += 6.0
        with self.assertLogs('subreader', level='WARNING'):
            self.assertTrue(self.watchdog.check())

    def test_thread_starts_and_stops(self):
        watchdog = FreezeWatchdog(check_interval=0.01)
        watchdog.start()
        watchdog.stop()
        watchdog._thread.join(timeout=1)
        self.assertFalse(watchdog._thread.is_alive())


if __name__ == '__main__':
    unittest.main()
