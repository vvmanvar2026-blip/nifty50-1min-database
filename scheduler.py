"""Scheduler for automatic NIFTY 50 Index data collection"""

import schedule
import time
import logging
from datetime import datetime
from nifty50_fetcher import NIFTY50IndexFetcher
from config import DATA_DIR, LOGS_DIR, LOG_LEVEL

# Configure logging
logging.basicConfig(
    level=LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOGS_DIR / "scheduler.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class NIFTY50Scheduler:
    """Scheduler for automated NIFTY 50 data fetching"""
    
    def __init__(self):
        self.fetcher = NIFTY50IndexFetcher(output_dir=str(DATA_DIR))
        logger.info("NIFTY 50 Scheduler initialized")
    
    def fetch_daily(self):
        """Fetch daily NIFTY 50 1-minute data"""
        logger.info("Starting daily NIFTY 50 data fetch...")
        try:
            df = self.fetcher.get_latest_data()
            if df is not None:
                timestamp = datetime.now().strftime("%Y%m%d")
                filepath = self.fetcher.save_to_csv(df, f"NIFTY50_1min_{timestamp}.csv")
                logger.info(f"✓ Daily fetch completed: {filepath}")
            else:
                logger.warning("No data retrieved in daily fetch")
        except Exception as e:
            logger.error(f"Error in daily fetch: {str(e)}")
    
    def fetch_weekly(self):
        """Fetch weekly NIFTY 50 1-minute data"""
        logger.info("Starting weekly NIFTY 50 data fetch...")
        try:
            df = self.fetcher.fetch_1min_data(days=7)
            if df is not None:
                timestamp = datetime.now().strftime("%Y%m%d")
                filepath = self.fetcher.save_to_csv(df, f"NIFTY50_1min_weekly_{timestamp}.csv")
                logger.info(f"✓ Weekly fetch completed: {filepath}")
            else:
                logger.warning("No data retrieved in weekly fetch")
        except Exception as e:
            logger.error(f"Error in weekly fetch: {str(e)}")
    
    def schedule_tasks(self):
        """Schedule automated tasks"""
        # Run daily fetch at 4:00 PM (after market close)
        schedule.every().day.at("16:00").do(self.fetch_daily)
        logger.info("✓ Scheduled daily fetch at 16:00")
        
        # Run weekly fetch every Friday at 5:00 PM
        schedule.every().friday.at("17:00").do(self.fetch_weekly)
        logger.info("✓ Scheduled weekly fetch every Friday at 17:00")
    
    def run(self):
        """Run the scheduler"""
        self.schedule_tasks()
        logger.info("Scheduler running...")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)
        except KeyboardInterrupt:
            logger.info("Scheduler stopped")


if __name__ == "__main__":
    scheduler = NIFTY50Scheduler()
    scheduler.run()
