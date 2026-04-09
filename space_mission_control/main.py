"""
main.py
Entry point for the Space Mission Control application.
"""

import sys
import os

# Ensure the package root is on the path when run directly
sys.path.insert(0, os.path.dirname(__file__))

from ui.app import ControlCenterApp

if __name__ == "__main__":
    app = ControlCenterApp()
    app.mainloop()
