"""Configuration settings for NIFTY 50 Index database"""

import os
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"
ARCHIVE_DIR = PROJECT_ROOT / "archive"

# Create directories
for directory in [DATA_DIR, LOGS_DIR, ARCHIVE_DIR]:
    directory.mkdir(exist_ok=True)

# NIFTY 50 Configuration
NIFTY50_TICKER = "^NSEI"
INTERVAL = "1m"  # 1-minute candlestick

# Data fetching settings
DEFAULT_DAYS = 1  # Fetch 1 day of data by default
BATCH_SIZE = 5  # Number of days to fetch in batch

# CSV file settings
CSV_COLUMNS = ['Datetime', 'Date', 'Time', 'Index', 'Open', 'High', 'Low', 'Close', 'Volume']
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# Logging settings
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
