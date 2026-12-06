"""
Application logging: rotating log file, crash capture, and UI freeze watchdog.
"""
import faulthandler
import logging
import os
import sys
import threading
import time
import traceback
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOG_FILE_NAME = 'subreader.log'
CRASH_FILE_NAME = 'crash.log'
MAX_LOG_BYTES = 1_000_000
LOG_BACKUP_COUNT = 3
LOG_FORMAT = '%(asctime)s %(levelname)s [%(threadName)s] %(name)s: %(message)s'
FREEZE_THRESHOLD_SECONDS = 5.0
WATCHDOG_CHECK_INTERVAL_SECONDS = 1.0

logger = logging.getLogger('subreader')
_crash_file = None


def get_log_dir():
    """Return the XDG state folder for SubReader logs."""
    state_home = os.environ.get('XDG_STATE_HOME') or str(Path.home() / '.local' / 'state')
    return Path(state_home) / 'subreader'


def setup_logging(log_dir=None):
    """
    Send log records to a rotating file and install crash hooks.

    Falls back to stderr when the log folder cannot be created.

    Args:
        log_dir (Path, optional): Folder for log files; defaults to get_log_dir()

    Returns:
        Path | None: Log file path, or None when logging to stderr only
    """
    log_dir = Path(log_dir) if log_dir else get_log_dir()
    log_path = log_dir / LOG_FILE_NAME

    try:
        log_dir.mkdir(parents=True, exist_ok=True)
        handler = RotatingFileHandler(
            log_path, maxBytes=MAX_LOG_BYTES, backupCount=LOG_BACKUP_COUNT, encoding='utf-8'
        )
    except OSError as error:
        handler = logging.StreamHandler(sys.stderr)
        log_path = None
        sys.stderr.write(f"SubReader: cannot write log to {log_dir}: {error}\n")

    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    root_logger = logging.getLogger()
    root_logger.addHandler(handler)
    root_logger.setLevel(logging.INFO)

    sys.excepthook = log_unhandled_exception
    if log_path is not None:
        _enable_faulthandler(log_dir / CRASH_FILE_NAME)

    return log_path


def _enable_faulthandler(crash_path):
    """Write native crash tracebacks (segfaults, aborts) to a separate crash file."""
    global _crash_file
    try:
        _crash_file = open(crash_path, 'a', encoding='utf-8')
        faulthandler.enable(file=_crash_file, all_threads=True)
    except OSError:
        logger.exception("Cannot enable native crash log at %s", crash_path)


def log_unhandled_exception(exc_type, exc_value, exc_traceback):
    """sys.excepthook: log unhandled exceptions (not Ctrl+C), then print them as usual."""
    if not issubclass(exc_type, KeyboardInterrupt):
        logger.critical("Unhandled exception", exc_info=(exc_type, exc_value, exc_traceback))
    sys.__excepthook__(exc_type, exc_value, exc_traceback)


def report_tk_callback_exception(exc_type, exc_value, exc_traceback):
    """Tk report_callback_exception: log errors raised in button, key, and timer callbacks."""
    logger.error("Exception in Tk callback", exc_info=(exc_type, exc_value, exc_traceback))


class FreezeWatchdog:
    """
    Detect UI freezes: the Tk loop calls beat() regularly; a background thread
    dumps all thread stacks to the log when beats stop for longer than the threshold.
    """

    def __init__(self, threshold=FREEZE_THRESHOLD_SECONDS,
                 check_interval=WATCHDOG_CHECK_INTERVAL_SECONDS, clock=time.monotonic):
        self._threshold = threshold
        self._check_interval = check_interval
        self._clock = clock
        self._last_beat = clock()
        self._freeze_reported = False
        self._stop_event = threading.Event()
        self._thread = None

    def beat(self):
        """Record that the UI loop is alive; log recovery after a reported freeze."""
        now = self._clock()
        if self._freeze_reported:
            logger.warning("UI responsive again after %.1f s", now - self._last_beat)
            self._freeze_reported = False
        self._last_beat = now

    def check(self):
        """Dump thread stacks once per freeze; return True when a freeze was reported now."""
        stalled_for = self._clock() - self._last_beat
        if self._freeze_reported or stalled_for <= self._threshold:
            return False
        self._freeze_reported = True
        logger.warning("UI not responding for %.1f s; thread stacks:\n%s",
                       stalled_for, format_all_thread_stacks())
        return True

    def start(self):
        """Start checking in a daemon thread."""
        self._last_beat = self._clock()
        self._thread = threading.Thread(target=self._run, name='FreezeWatchdog', daemon=True)
        self._thread.start()

    def stop(self):
        """Stop the checking thread."""
        self._stop_event.set()

    def _run(self):
        while not self._stop_event.wait(self._check_interval):
            self.check()


def format_all_thread_stacks():
    """Return the current stack of every thread as text."""
    thread_names = {thread.ident: thread.name for thread in threading.enumerate()}
    sections = []
    for thread_id, frame in sys._current_frames().items():
        name = thread_names.get(thread_id, 'unknown')
        stack = ''.join(traceback.format_stack(frame))
        sections.append(f"Thread {name} ({thread_id}):\n{stack}")
    return '\n'.join(sections)
