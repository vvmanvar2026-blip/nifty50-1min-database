import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import os
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class NIFTY50IndexFetcher:
    """Fetch NIFTY 50 Index 1-minute candlestick data"""
    
    # NIFTY 50 Index ticker
    NIFTY50_TICKER = "^NSEI"  # Yahoo Finance ticker for NIFTY 50
    
    def __init__(self, output_dir="data"):
        """
        Initialize the fetcher
        
        Args:
            output_dir (str): Directory to save CSV files
        """
        self.output_dir = output_dir
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        logger.info(f"Output directory: {self.output_dir}")
    
    def fetch_1min_data(self, days=1):
        """
        Fetch NIFTY 50 Index 1-minute candlestick data
        
        Args:
            days (int): Number of days of historical data to fetch
        
        Returns:
            pd.DataFrame: DataFrame with OHLCV data
        """
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        logger.info(f"Fetching NIFTY 50 Index 1-minute data from {start_date.date()} to {end_date.date()}...")
        
        try:
            # Download 1-minute interval data
            df = yf.download(
                self.NIFTY50_TICKER,
                start=start_date,
                end=end_date,
                interval="1m",
                progress=False
            )
            
            if df.empty:
                logger.warning("No data available for the specified period")
                return None
            
            # Reset index to make Datetime a column
            df = df.reset_index()
            
            # Rename columns
            df.columns = ['Datetime', 'Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume']
            
            # Add metadata columns
            df['Index'] = 'NIFTY 50'
            df['Date'] = df['Datetime'].dt.date
            df['Time'] = df['Datetime'].dt.time
            
            # Reorder columns
            df = df[['Datetime', 'Date', 'Time', 'Index', 'Open', 'High', 'Low', 'Close', 'Volume']]
            
            # Remove Adj Close if present
            if 'Adj Close' in df.columns:
                df = df.drop('Adj Close', axis=1)
            
            logger.info(f"✓ Successfully fetched {len(df)} records")
            return df
            
        except Exception as e:
            logger.error(f"Error fetching data: {str(e)}")
            return None
    
    def fetch_multiple_days(self, days_list):
        """
        Fetch data for multiple days and combine into one DataFrame
        
        Args:
            days_list (list): List of number of days for each fetch
        
        Returns:
            pd.DataFrame: Combined DataFrame
        """
        
        all_data = []
        
        for days in days_list:
            df = self.fetch_1min_data(days=days)
            if df is not None:
                all_data.append(df)
        
        if all_data:
            combined_df = pd.concat(all_data, ignore_index=True)
            # Remove duplicates
            combined_df = combined_df.drop_duplicates(subset=['Datetime'])
            combined_df = combined_df.sort_values('Datetime').reset_index(drop=True)
            return combined_df
        
        return None
    
    def save_to_csv(self, df, filename=None):
        """
        Save DataFrame to CSV file
        
        Args:
            df (pd.DataFrame): DataFrame to save
            filename (str): Output filename (optional)
        
        Returns:
            str: Path to saved file
        """
        
        if df is None or df.empty:
            logger.warning("No data to save")
            return None
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"NIFTY50_1min_{timestamp}.csv"
        
        filepath = os.path.join(self.output_dir, filename)
        df.to_csv(filepath, index=False)
        logger.info(f"✓ Data saved to {filepath}")
        logger.info(f"  Total records: {len(df)}")
        
        return filepath
    
    def get_latest_data(self):
        """
        Get today's NIFTY 50 Index 1-minute data
        
        Returns:
            pd.DataFrame: Today's OHLCV data
        """
        
        df = self.fetch_1min_data(days=1)
        return df
    
    def display_sample(self, df, rows=10):
        """
        Display sample data
        
        Args:
            df (pd.DataFrame): DataFrame to display
            rows (int): Number of rows to display
        """
        
        if df is not None:
            print("\n--- Sample Data ---")
            print(df.head(rows).to_string(index=False))
            print(f"\nShape: {df.shape}")
            print(f"Date Range: {df['Datetime'].min()} to {df['Datetime'].max()}")
            print(f"\nData Info:")
            print(df.info())


def main():
    """Main execution function"""
    
    # Initialize fetcher
    fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
    
    # Fetch today's 1-minute data
    df = fetcher.get_latest_data()
    
    if df is not None:
        # Display sample
        fetcher.display_sample(df)
        
        # Save to CSV
        filepath = fetcher.save_to_csv(df, "NIFTY50_1min_latest.csv")
    else:
        logger.error("Failed to fetch data")


if __name__ == "__main__":
    main()
