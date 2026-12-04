"""
Shared test setup for GUI tests: isolates user preferences and stubs ttk styling.
"""
import os
import tempfile
from unittest.mock import Mock, patch

from config import Config

_patchers = []
_temp_dir = None


def start_gui_test_environment():
    """Point preferences at a temp XDG dir and stub ttk.Style for mocked Tk roots."""
    global _temp_dir
    _temp_dir = tempfile.TemporaryDirectory()
    _patchers.extend([
        patch.dict(os.environ, {'XDG_CONFIG_HOME': _temp_dir.name}),
        patch('tkinter.ttk.Style'),
    ])
    for patcher in _patchers:
        patcher.start()


def stop_gui_test_environment():
    """Undo start_gui_test_environment."""
    while _patchers:
        _patchers.pop().stop()
    _temp_dir.cleanup()


def default_config():
    """Load the project's default config.yaml as a dict."""
    return Config().load_config()


def make_config_mock():
    """Create a Config mock returning real default preferences, layout and icon settings."""
    config = Config()
    config_data = default_config()
    config_mock = Mock()
    config_mock.load_user_preferences.return_value = config._get_default_user_preferences()
    config_mock.get_layout_settings.return_value = config.get_layout_settings(config_data)
    config_mock.get_icon_settings.return_value = config.get_icon_settings(config_data)
    return config_mock
