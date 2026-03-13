"""WSGI entry point — imports the Flask app from src/."""
import sys
import os

# Add src/ to the Python path so imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from app import app  # noqa: E402

if __name__ == "__main__":
    app.run()
