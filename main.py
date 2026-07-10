"""
main.py
-------
Entry point of the application. Run this file to launch the
Text Encryption Tool GUI.
"""

from gui import launch_app  # import the function that builds and runs the GUI

if __name__ == "__main__":
    # This check ensures the app only launches when this file is run directly
    # (not when imported as a module elsewhere)
    launch_app()