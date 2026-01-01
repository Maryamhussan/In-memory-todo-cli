#!/usr/bin/env python3
"""
Main marking executable for the task CLI application.
"""

import sys
import os

# Add the src directory to the path so we can import the todo module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo.main import main as marking_main

if __name__ == "__main__":
    sys.exit(marking_main())