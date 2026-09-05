"""Data analysis and statistics for NIFTY 50 Index"""

import pandas as pd
import numpy as np
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NIFTY50Analyzer:
    """Analyze NIFTY 50 Index data"""
    
    def __init__(self, csv_path):
        """
        Initialize analyzer with CSV file
        
        Args:
            csv_path (str): Path to CSV file
        """
        try:
            self.df = pd.read_csv(csv_path)
            self.df['Datetime'] = pd.to_datetime(self.df['Datetime'])
            logger.info(f"Loaded data from {csv_path}")
        except Exception as e:
            logger.error(f"Error loading CSV: {str(e)}")
            self.df = None
    
    def get_statistics(self):
        """Get basic statistics"""
        if self.df is None:
            return None
        
        stats = {
            'total_records': len(self.df),
            'date_range': f"{self.df['Datetime'].min()} to {self.df['Datetime'].max()}",
            'open_mean': self.df['Open'].mean(),
            'high_max': self.df['High'].max(),
            'low_min': self.df['Low'].min(),
            'close_mean': self.df['Close'].mean(),
            'volume_mean': self.df['Volume'].mean(),
            'volume_total': self.df['Volume'].sum(),
        }
        return stats
    
    def calculate_returns(self):
        """Calculate returns from close prices"""
        if self.df is None:
            return None
        
        self.df['Returns'] = self.df['Close'].pct_change() * 100
        return self.df[['Datetime', 'Close', 'Returns']]
    
    def calculate_daily_summary(self):
        """Generate daily summary statistics"""
        if self.df is None:
            return None
        
        daily_summary = self.df.groupby('Date').agg({
            'Open': 'first',
            'High': 'max',
            'Low': 'min',
            'Close': 'last',
            'Volume': 'sum'
        }).reset_index()
        
        daily_summary.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume']
        daily_summary['Change'] = daily_summary['Close'] - daily_summary['Open']
        daily_summary['Change_%'] = (daily_summary['Change'] / daily_summary['Open'] * 100).round(2)
        
        return daily_summary
    
    def display_stats(self):
        """Display statistics"""
        if self.df is None:
            print("No data loaded")
            return
        
        stats = self.get_statistics()
        print("\n--- NIFTY 50 Statistics ---")
        for key, value in stats.items():
            if isinstance(value, float):
                print(f"{key}: {value:.2f}")
            else:
                print(f"{key}: {value}")
        
        print("\n--- Daily Summary ---")
        daily = self.calculate_daily_summary()
        print(daily.to_string(index=False))


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        analyzer = NIFTY50Analyzer(sys.argv[1])
        analyzer.display_stats()
    else:
        print("Usage: python data_analyzer.py <csv_file_path>")
