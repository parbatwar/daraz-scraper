"""
Cleans raw scraped Daraz data using pandas
"""

import re
from datetime import datetime
from pathlib import Path

import pandas as pd
from loguru import logger

from src.config import DATA_PROCESSED


class DataCleaner:
    """Cleans raw scraped product data"""

    def __init__(self):
        self.df = None

    def load(self, data):
        """Load data from a CSV path or list of dicts"""
        if isinstance(data, (str, Path)):
            self.df = pd.read_csv(data)
        else:
            self.df = pd.DataFrame(data)

        logger.info(f"Loaded {len(self.df)} records")
        return self

    def remove_duplicates(self):
        original = len(self.df)
        self.df = self.df.drop_duplicates(subset=["title", "price"], keep="first")
        removed = original - len(self.df)
        if removed > 0:
            logger.info(f"Removed {removed} duplicate rows")
        return self

    def clean_prices(self):
        def clean_price(price):
            if pd.isna(price) or price == "N/A":
                return None
            try:
                # Remove Rs., commas, and spaces
                cleaned = re.sub(r"[Rs.,\s]+", "", str(price))
                # Remove any remaining non-numeric except decimal
                cleaned = re.sub(r"[^\d.]", "", cleaned)

                if not cleaned:
                    return None

                # Convert to float
                value = float(cleaned)

                # If price is very small (< 10), multiply by 1000
                # Example: 0.599 -> 599, 1.296 -> 1296
                if value < 10:
                    # Try to remove decimal and convert
                    cleaned_no_decimal = cleaned.replace(".", "")
                    if cleaned_no_decimal:
                        return float(cleaned_no_decimal)

                return value
            except Exception:
                return None

        self.df["price_clean"] = self.df["price"].apply(clean_price)

        # Show sample prices
        valid_prices = self.df["price_clean"].dropna()
        if len(valid_prices) > 0:
            sample = valid_prices.head(5).tolist()
            logger.info(f"   Sample prices: {sample}")

        return self

    def clean_ratings(self):
        def clean_rating(rating):
            if pd.isna(rating) or rating == "N/A":
                return None
            try:
                # Extract number from "(216)" or "216"
                match = re.search(r"(\d+)", str(rating))
                return float(match.group(1)) if match else None
            except Exception:
                return None

        self.df["rating_clean"] = self.df["rating"].apply(clean_rating)
        return self

    def clean_discounts(self):
        def clean_discount(discount):
            if pd.isna(discount) or discount == "N/A":
                return None
            try:
                # Extract number from "40% Off" or "40%"
                match = re.search(r"(\d+)%", str(discount))
                return int(match.group(1)) if match else None
            except Exception:
                return None

        self.df["discount_clean"] = self.df["discount"].apply(clean_discount)
        return self

    def add_price_category(self):
        def category(price):
            if pd.isna(price):
                return "Unknown"
            elif price < 1000:
                return "Budget"
            elif price < 5000:
                return "Mid-range"
            elif price < 10000:
                return "Premium"
            else:
                return "Luxury"

        self.df["price_category"] = self.df["price_clean"].apply(category)
        return self

    def clean(self):
        """Run the full cleaning pipeline"""
        logger.info("Starting cleaning pipeline...")

        self.remove_duplicates()
        self.clean_prices()
        self.clean_ratings()
        self.clean_discounts()
        self.add_price_category()

        final_cols = [
            "title",
            "seller",
            "price_clean",
            "rating_clean",
            "discount_clean",
            "price_category",
            "search_term",
        ]
        self.df = self.df[final_cols].copy()
        self.df.columns = [
            "product_title",
            "seller",
            "price_rs",
            "rating",
            "discount_percent",
            "price_category",
            "search_term",
        ]

        logger.success(f"Cleaning complete: {len(self.df)} records")
        return self.df

    def save(self, filename=None):
        """Save cleaned data to CSV"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"cleaned_{timestamp}.csv"

        filepath = DATA_PROCESSED / filename
        self.df.to_csv(filepath, index=False, encoding="utf-8")
        logger.success(f"Saved cleaned data to: {filepath}")
        return filepath
