"""config.py — تنظیمات پروژه"""
import os
from pathlib import Path
from dotenv import load_dotenv

ENV_PATH = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
BOT_USERNAME = os.getenv("BOT_USERNAME", "Sieve_numbers_bot").strip()
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()

VERSION = "1.0.0"
PROJECT_NAME = "RX Sieve"
PROJECT_NAME_FA = "غربال سریع"
CREATOR = "حسام فیضی"

MAX_RANGE_SIZE = 5000
MIN_RANGE = 1
MAX_RANGE_END = 100000
