"""
Main entry point for SubReader application.
"""
from .gui import SubReaderGUI


def main():
    """Main entry point for the SubReader application."""
    app = SubReaderGUI()
    app.run()


if __name__ == "__main__":
    main()
