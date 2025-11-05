"""Initialize the backend package and adjust the import path for CI/CD."""

import os
import sys

# Ensure the backend directory is on the Python path when running from inside it
sys.path.append(os.path.dirname(__file__))
