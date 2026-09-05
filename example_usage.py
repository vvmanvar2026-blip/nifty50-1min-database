"""Example usage of NIFTY 50 Index data fetcher"""

from nifty50_fetcher import NIFTY50IndexFetcher
from data_analyzer import NIFTY50Analyzer
import pandas as pd

def example_1_fetch_latest():
    """Example 1: Fetch and save latest 1-minute data"""
    print("\n=== Example 1: Fetch Latest Data ===")
    
    fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
    df = fetcher.get_latest_data()
    
    if df is not None:
        fetcher.display_sample(df, rows=5)
        fetcher.save_to_csv(df, "NIFTY50_1min_latest.csv")

def example_2_fetch_multiple_days():
    """Example 2: Fetch multiple days of data"""
    print("\n=== Example 2: Fetch Multiple Days ===")
    
    fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
    df = fetcher.fetch_1min_data(days=5)  # Fetch 5 days
    
    if df is not None:
        fetcher.display_sample(df, rows=5)
        fetcher.save_to_csv(df, "NIFTY50_1min_5days.csv")

def example_3_analyze_data():
    """Example 3: Analyze fetched data"""
    print("\n=== Example 3: Analyze Data ===")
    
    # First fetch data
    fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
    df = fetcher.get_latest_data()
    
    if df is not None:
        filepath = fetcher.save_to_csv(df, "NIFTY50_1min_analysis.csv")
        
        # Now analyze
        analyzer = NIFTY50Analyzer(filepath)
        analyzer.display_stats()

def example_4_daily_summary():
    """Example 4: Generate daily summary"""
    print("\n=== Example 4: Daily Summary ===")
    
    fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
    df = fetcher.fetch_1min_data(days=7)  # 7 days for multiple days
    
    if df is not None:
        filepath = fetcher.save_to_csv(df, "NIFTY50_1min_weekly.csv")
        analyzer = NIFTY50Analyzer(filepath)
        
        print("\n--- Daily Summary ---")
        daily_summary = analyzer.calculate_daily_summary()
        print(daily_summary.to_string(index=False))
        
        # Save daily summary
        daily_summary.to_csv("nifty50_data/NIFTY50_daily_summary.csv", index=False)
        print("\n✓ Daily summary saved to NIFTY50_daily_summary.csv")

def example_5_returns_analysis():
    """Example 5: Calculate and analyze returns"""
    print("\n=== Example 5: Returns Analysis ===")
    
    fetcher = NIFTY50IndexFetcher(output_dir="nifty50_data")
    df = fetcher.get_latest_data()
    
    if df is not None:
        filepath = fetcher.save_to_csv(df, "NIFTY50_1min_returns.csv")
        analyzer = NIFTY50Analyzer(filepath)
        
        returns_df = analyzer.calculate_returns()
        print("\n--- Returns Analysis ---")
        print(returns_df.describe())
        
        print(f"\nPositive returns: {(returns_df['Returns'] > 0).sum()} minutes")
        print(f"Negative returns: {(returns_df['Returns'] < 0).sum()} minutes")
        print(f"Average return: {returns_df['Returns'].mean():.4f}%")

if __name__ == "__main__":
    print("NIFTY 50 Index 1-Minute Database - Usage Examples")
    print("=" * 50)
    
    try:
        # Run examples
        example_1_fetch_latest()
        # example_2_fetch_multiple_days()  # Uncomment to run
        # example_3_analyze_data()         # Uncomment to run
        # example_4_daily_summary()        # Uncomment to run
        # example_5_returns_analysis()     # Uncomment to run
        
        print("\n" + "=" * 50)
        print("✓ Examples completed!")
        print("Check 'nifty50_data' folder for CSV files.")
        
    except Exception as e:
        print(f"Error: {str(e)}")
