"""
Script to process and analyze the email datasets
"""

import pandas as pd
import json
from pathlib import Path

def load_dataset(filepath: str) -> pd.DataFrame:
    """Load dataset from CSV file"""
    return pd.read_csv(filepath)

def analyze_dataset(df: pd.DataFrame, dataset_name: str):
    """Analyze and print statistics about the dataset"""
    print(f"\n{'='*80}")
    print(f"Dataset: {dataset_name}")
    print(f"{'='*80}")
    print(f"Total emails: {len(df)}")
    print(f"Unique customers: {df['customer_id'].nunique()}")
    print(f"Unique tags: {df['tag'].nunique()}")
    
    print(f"\nTag distribution:")
    tag_counts = df['tag'].value_counts()
    for tag, count in tag_counts.items():
        print(f"  {tag}: {count}")
    
    print(f"\nCustomer distribution:")
    customer_counts = df['customer_id'].value_counts()
    for customer, count in customer_counts.items():
        print(f"  {customer}: {count}")
    
    print(f"\nSample emails:")
    for idx, row in df.head(3).iterrows():
        print(f"\n  Email ID: {row['email_id']}")
        print(f"  Customer: {row['customer_id']}")
        print(f"  Subject: {row['subject']}")
        print(f"  Tag: {row['tag']}")

def main():
    datasets_dir = Path("datasets")
    
    # Process small dataset
    small_path = datasets_dir / "small_datasets.csv"
    if small_path.exists():
        small_df = load_dataset(str(small_path))
        analyze_dataset(small_df, "Small Dataset")
    else:
        print(f"Small dataset not found: {small_path}")
    
    # Process large dataset
    large_path = datasets_dir / "large_datasets.csv"
    if large_path.exists():
        large_df = load_dataset(str(large_path))
        analyze_dataset(large_df, "Large Dataset")
    else:
        print(f"Large dataset not found: {large_path}")

if __name__ == "__main__":
    main()

