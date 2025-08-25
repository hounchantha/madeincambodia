#!/usr/bin/env python3
"""
WSGI configuration for cPanel deployment
This file is required by cPanel's Python app hosting
"""

import sys
import os

# Add your project directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import your Flask application
from api_server import app as application

# This is what cPanel will call
if __name__ == "__main__":
    application.run()