"""happili Configuration."""
import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "happili-dev-key-change-in-production")
    DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "entries")
    WAITLIST_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "waitlist.json")
    DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"
