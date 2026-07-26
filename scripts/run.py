"""
Main entry point — runs the full scrape + clean pipeline
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.scraper import DarazScraper
from src.cleaner import DataCleaner
from loguru import logger


def main():
    print("\n" + "=" * 60)
    print("DARAZ SCRAPER PIPELINE")
    print("=" * 60)

    logger.info("STEP 1: Scraping")
    scraper = DarazScraper()
    data = scraper.scrape()

    if not data:
        print("\nNo data scraped.")
        print("This usually means the HTML class names in .env are outdated.")
        print("Inspect Daraz manually (right-click -> Inspect) and update .env")
        return

    raw_file = scraper.save()
    print(f"\nRaw data saved: {raw_file}")

    logger.info("STEP 2: Cleaning")
    cleaner = DataCleaner()
    cleaner.load(raw_file)
    cleaned_df = cleaner.clean()
    cleaned_file = cleaner.save()

    print(f"Cleaned data saved: {cleaned_file}")

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total products: {len(cleaned_df)}")
    if "price_category" in cleaned_df.columns:
        print("Price categories:")
        for cat in cleaned_df["price_category"].unique():
            count = len(cleaned_df[cleaned_df["price_category"] == cat])
            print(f"  - {cat}: {count}")
    print("=" * 60)
    print("\nPipeline complete.")


if __name__ == "__main__":
    main()
