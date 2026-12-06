#!/usr/bin/env python3
"""
Simple launcher script for SubReader application.
"""
import sys
import signal
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / "src"))

from gui import SubReaderGUI

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully."""
    print('\nReceived Ctrl+C, exiting gracefully...')
    sys.exit(0)

def main():
    """Launch SubReader application."""
    # Set up signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    # Import main module to use argument parsing
    from main import parse_arguments, validate_file_path, start_logging
    
    # Parse command-line arguments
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
