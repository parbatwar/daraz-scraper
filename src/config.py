"""
Configuration settings for the Daraz scraper
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
LOGS_DIR = PROJECT_ROOT / "logs"

# Create directories if they don't exist
DATA_RAW.mkdir(parents=True, exist_ok=True)
DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Scraper settings (from .env, with defaults)
SEARCH_TERM = os.getenv("SEARCH_TERM", "headphones")
PAGES_TO_SCRAPE = int(os.getenv("PAGES_TO_SCRAPE", "2"))
HEADLESS_MODE = os.getenv("HEADLESS_MODE", "false").lower() == "true"

# Daraz URL
DARAZ_BASE_URL = os.getenv("DARAZ_BASE_URL", "https://www.daraz.com.np/catalog/")

# HTML Class Names — PLACEHOLDERS, must update after inspecting Daraz manually
PRODUCT_CONTAINER = os.getenv("PRODUCT_CONTAINER", "c1qUq9")
TITLE_CLASS = os.getenv("TITLE_CLASS", "RfADt")
PRICE_CLASS = os.getenv("PRICE_CLASS", "aBrP0")
RATING_CLASS = os.getenv("RATING_CLASS", "qzqFw")
SELLER_CLASS = os.getenv("SELLER_CLASS", "c3UoU8")
DISCOUNT_CLASS = os.getenv("DISCOUNT_CLASS", "c1Hqwl")
