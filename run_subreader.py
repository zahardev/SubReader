#!/usr/bin/env python3
"""
Simple launcher script for SubReader application.
"""
import sys
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / "src"))

from gui import SubReaderGUI

def main():
    """Launch SubReader application."""
    app = SubReaderGUI()
    app.run()

if __name__ == "__main__":
    main()
