# NIFTY 50 Index 1-Minute Database

A Python project to fetch, store, and analyze NIFTY 50 Index 1-minute candlestick data in CSV format.

## Overview

This project provides tools to:
- **Fetch** NIFTY 50 Index 1-minute OHLCV (Open, High, Low, Close, Volume) data
- **Store** data in CSV format for easy analysis
- **Schedule** automatic daily/weekly data collection
- **Analyze** price movements and generate statistics

## Features

✅ **1-Minute Candlestick Data** - High-frequency market data
✅ **Easy CSV Export** - Simple CSV format for Excel/analysis
✅ **Batch Processing** - Fetch multiple days of data
✅ **Automated Scheduling** - Daily/weekly automatic data collection
✅ **Data Analysis** - Built-in statistical analysis tools
✅ **Logging** - Comprehensive logging for debugging

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/vvmanvar2026-blip/nifty50-1min-database.git
   cd nifty50-1min-database
   ```

2. **Create virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Fetch Latest 1-Minute Data

```python
from nifty50_fetcher import NIFTY50IndexFetcher

fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
df = fetcher.get_latest_data()  # Fetch today's data
fetcher.save_to_csv(df, "NIFTY50_1min_latest.csv")
```

### 2. Fetch Multiple Days

```python
fetcher = NIFTY50IndexFetcher()
df = fetcher.fetch_1min_data(days=5)  # Fetch 5 days of data
fetcher.save_to_csv(df, "NIFTY50_1min_5days.csv")
```

### 3. Run from Command Line

```bash
# Fetch latest data
python nifty50_fetcher.py

# Analyze existing CSV
python data_analyzer.py nifty50_data/NIFTY50_1min_latest.csv
```

### 4. Schedule Automatic Collection

```bash
python scheduler.py
```

This will:
- Fetch data daily at 4:00 PM
- Fetch weekly data every Friday at 5:00 PM
- Log all activities to `logs/scheduler.log`

## CSV Format

The output CSV contains the following columns:

| Column   | Description |
|----------|-------------|
| Datetime | Date and time of the candlestick (YYYY-MM-DD HH:MM:SS) |
| Date     | Date (YYYY-MM-DD) |
| Time     | Time (HH:MM:SS) |
| Index    | Always "NIFTY 50" |
| Open     | Opening price |
| High     | Highest price in the minute |
| Low      | Lowest price in the minute |
| Close    | Closing price |
| Volume   | Trading volume |

### Example CSV Output

```
Datetime,Date,Time,Index,Open,High,Low,Close,Volume
2026-09-05 09:15:00,2026-09-05,09:15:00,NIFTY 50,24500.25,24520.50,24495.75,24515.00,15000000
2026-09-05 09:16:00,2026-09-05,09:16:00,NIFTY 50,24515.00,24530.25,24510.50,24525.75,12500000
2026-09-05 09:17:00,2026-09-05,09:17:00,NIFTY 50,24525.75,24535.50,24520.00,24530.25,14000000
```

## Project Structure

```
nifty50-1min-database/
├── nifty50_fetcher.py      # Main data fetcher class
├── scheduler.py            # Automated scheduling
├── data_analyzer.py        # Data analysis tools
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── data/                   # CSV data files (auto-created)
├── logs/                   # Log files (auto-created)
└── archive/                # Archived data (auto-created)
```

## Configuration

Edit `config.py` to customize:

```python
# Default days to fetch
DEFAULT_DAYS = 1

# Batch size for multiple fetches
BATCH_SIZE = 5

# Output directories
DATA_DIR = "data"
LOGS_DIR = "logs"
ARCHIVE_DIR = "archive"
```

## Data Analysis Examples

### Get Statistics

```python
from data_analyzer import NIFTY50Analyzer

analyzer = NIFTY50Analyzer("nifty50_data/NIFTY50_1min_latest.csv")
stats = analyzer.get_statistics()
print(stats)
```

### Calculate Daily Summary

```python
analyzer = NIFTY50Analyzer("nifty50_data/NIFTY50_1min_latest.csv")
daily = analyzer.calculate_daily_summary()
print(daily)
```

### Calculate Returns

```python
analyzer = NIFTY50Analyzer("nifty50_data/NIFTY50_1min_latest.csv")
returns = analyzer.calculate_returns()
print(returns)
```

## Data Sources

This project uses **Yahoo Finance** (via yfinance library) to fetch NIFTY 50 data.

- **Ticker**: ^NSEI (NIFTY 50 Index)
- **Interval**: 1 minute
- **Data Availability**: Last 60 days typically available

## Limitations

- Yahoo Finance has rate limiting; use reasonable intervals
- 1-minute data is available for recent periods only (~60 days)
- Market hours data only (9:15 AM - 3:30 PM IST)
- No intraday data before 9:15 AM or after 3:30 PM

## Troubleshooting

### No data returned?
- Ensure markets are open (Mon-Fri, 9:15 AM - 3:30 PM IST)
- Check internet connection
- Verify ticker symbol (^NSEI)

### Connection timeout?
- Reduce batch size in config
- Add delays between requests
- Check network stability

### Permission denied for data directory?
- Ensure write permissions in project folder
- Run script with appropriate privileges

## Output Files

### Data Directory
```
data/
├── NIFTY50_1min_20260905_143022.csv
├── NIFTY50_1min_latest.csv
└── NIFTY50_1min_20260829.csv
```

### Logs Directory
```
logs/
└── scheduler.log
```

## Contributing

Feel free to fork, modify, and contribute improvements!

## License

MIT License - Free to use and modify

## Support

For issues or questions, please create a GitHub issue.

## Disclaimer

This project is for educational and research purposes. Use at your own risk. Financial data is provided as-is without warranty. Always verify data from official sources before making trading decisions.

---

**Last Updated**: 2026-09-05
