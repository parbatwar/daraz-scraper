"""
Quick analysis of scraped data
"""

import pandas as pd
from pathlib import Path

# Find the latest cleaned file
cleaned_files = list(Path("data/processed").glob("cleaned_*.csv"))
if cleaned_files:
    latest = sorted(cleaned_files)[-1]
    df = pd.read_csv(latest)

    print("\n" + "=" * 60)
    print("📊 DATA ANALYSIS")
    print("=" * 60)

    print(f"\n📁 File: {latest.name}")
    print(f"📊 Total products: {len(df)}")

    print("\n💰 Price Statistics:")
    print(f"  Average: Rs. {df['price_rs'].mean():.2f}")
    print(f"  Min: Rs. {df['price_rs'].min():.2f}")
    print(f"  Max: Rs. {df['price_rs'].max():.2f}")

    print("\n⭐ Rating Statistics:")
    print(f"  Average: {df['rating'].mean():.1f} reviews")
    print(f"  Min: {df['rating'].min():.0f} reviews")
    print(f"  Max: {df['rating'].max():.0f} reviews")

    print("\n🏷️ Price Categories:")
    print(df["price_category"].value_counts())

    print("\n🔝 Top 5 Cheapest Products:")
    print(df.nsmallest(5, "price_rs")[["product_title", "price_rs", "rating"]])

    print("\n🔝 Top 5 Most Reviewed Products:")
    print(df.nlargest(5, "rating")[["product_title", "rating", "price_rs"]])

    print("\n" + "=" * 60)
