"""
Main entry point for SubReader application.
"""
import sys
import os
import argparse
import logging
import platform
import signal
import tkinter
from pathlib import Path

try:
    from .version import __version__
    from .gui import SubReaderGUI
    from .app_logging import setup_logging
except ImportError:
    from version import __version__
    from gui import SubReaderGUI
    from app_logging import setup_logging

logger = logging.getLogger(__name__)


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="SubReader - A Linux GUI text reader application",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  subreader                    # Open file selection interface
  subreader file.txt          # Open file.txt directly
  subreader --help            # Show this help message

File Requirements:
  - Only .txt files are supported
  - Files must be UTF-8 encoded
  - Maximum file size: 5MB

Exiting:
  - Press Ctrl+C to exit gracefully
        """
    )
    
    parser.add_argument(
        'file_path',
        nargs='?',
        help='Path to the text file to open'
    )
    
    return parser.parse_args()


def validate_file_path(file_path):
    """Validate file path and exit with error if invalid."""
    if not file_path:
        return None
    
    path = Path(file_path)
    
    # Check if file exists
    if not path.exists():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    # Check if it's a file (not directory)
    if not path.is_file():
        print(f"Error: Path is not a file: {file_path}")
        sys.exit(1)
    
    # Check file extension
    if path.suffix.lower() != '.txt':
        print(f"Error: Only .txt files are supported. Got: {path.suffix}")
        sys.exit(1)
    
    # Check file size (5MB limit)
    try:
        file_size = path.stat().st_size
        max_size = 5 * 1024 * 1024  # 5MB in bytes
        if file_size > max_size:
            print(f"Error: File too large. Maximum size is 5MB. File size: {file_size / (1024*1024):.1f}MB")
            sys.exit(1)
    except OSError:
        # File doesn't exist or can't be accessed - already handled above
        pass
    
    return str(path.resolve())


def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully."""
    print('\nReceived Ctrl+C, exiting gracefully...')
    sys.exit(0)


def start_logging():
    """Set up the log file and crash hooks, then log the runtime environment."""
    log_path = setup_logging()
    logger.info("SubReader %s starting (Python %s, Tk %s, desktop %s, log %s)",
                __version__, platform.python_version(), tkinter.TkVersion,
                os.environ.get('XDG_CURRENT_DESKTOP', 'unknown'), log_path)


def main():
    """Main entry point for the SubReader application."""
    # Set up signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    args = parse_arguments()
    
    start_logging()
    
    # Validate file path if provided
    validated_file_path = validate_file_path(args.file_path)
    
    # Create GUI with optional file path
    app = SubReaderGUI(file_path=validated_file_path)
    
    # If file path was provided, load it automatically
    if validated_file_path:
        app.run_application()
    
    app.run()


if __name__ == "__main__":
    main()
