"""
Daraz Scraper — extracts product listing data using Selenium
"""

import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from loguru import logger

from src.config import (
    SEARCH_TERM,
    PAGES_TO_SCRAPE,
    HEADLESS_MODE,
    DARAZ_BASE_URL,
    PRODUCT_CONTAINER,
    TITLE_CLASS,
    PRICE_CLASS,
    RATING_CLASS,
    SELLER_CLASS,
    DISCOUNT_CLASS,
    DATA_RAW,
)


class DarazScraper:
    """Scraper for Daraz product listings"""

    def __init__(self, search_term=None, pages=None):
        self.search_term = search_term or SEARCH_TERM
        self.pages = pages or PAGES_TO_SCRAPE
        self.driver = None
        self.products = []

        logger.info(
            f"Initialized scraper — search: '{self.search_term}', pages: {self.pages}"
        )

    def setup_driver(self):
        """Set up Chrome webdriver"""
        service = Service(ChromeDriverManager().install())
        options = webdriver.ChromeOptions()

        if HEADLESS_MODE:
            options.add_argument("--headless")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

        self.driver = webdriver.Chrome(service=service, options=options)
        logger.success("Chrome driver ready")

    def close_driver(self):
        if self.driver:
            self.driver.quit()

    def _get_text(self, container, class_name):
        """Safely extract text from an element inside a container"""
        try:
            element = container.find_element(By.CLASS_NAME, class_name)
            return element.text.strip()
        except NoSuchElementException:
            return "N/A"

    def scrape_page(self, page_num):
        """Scrape one page of results"""
        products = []
        try:
            wait = WebDriverWait(self.driver, 10)
            wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, PRODUCT_CONTAINER))
            )

            containers = self.driver.find_elements(By.CLASS_NAME, PRODUCT_CONTAINER)

            if not containers:
                logger.warning(
                    f"No products found on page {page_num} — class names may be outdated"
                )
                return products

            logger.info(f"Page {page_num}: found {len(containers)} product containers")

            for container in containers:
                product = {
                    "title": self._get_text(container, TITLE_CLASS),
                    "price": self._get_text(container, PRICE_CLASS),
                    "rating": self._get_text(container, RATING_CLASS),
                    "seller": self._get_text(container, SELLER_CLASS),
                    "discount": self._get_text(container, DISCOUNT_CLASS),
                    "search_term": self.search_term,
                    "scraped_at": datetime.now().isoformat(),
                }
                products.append(product)

            logger.success(f"Extracted {len(products)} products from page {page_num}")

        except TimeoutException:
            logger.error(f"Page {page_num} timed out waiting for products")
        except Exception as e:
            logger.error(f"Error scraping page {page_num}: {e}")

        return products

    def scrape(self):
        """Scrape all configured pages"""
        logger.info("Starting scrape...")
        try:
            self.setup_driver()

            for page in range(1, self.pages + 1):
                if page == 1:
                    url = f"{DARAZ_BASE_URL}?q={self.search_term}"
                else:
                    url = f"{DARAZ_BASE_URL}?q={self.search_term}&page={page}"

                logger.info(f"Loading page {page}: {url}")
                self.driver.get(url)
                time.sleep(3)

                page_products = self.scrape_page(page)
                self.products.extend(page_products)

                if not page_products:
                    logger.warning(f"No products on page {page}, stopping early")
                    break

            logger.success(f"Total products scraped: {len(self.products)}")

        except Exception as e:
            logger.error(f"Scraping failed: {e}")
        finally:
            self.close_driver()

        return self.products

    def save(self, filename=None):
        """Save raw scraped data to CSV"""
        if not self.products:
            logger.warning("No data to save")
            return None

        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"raw_{self.search_term}_{timestamp}.csv"

        filepath = DATA_RAW / filename
        df = pd.DataFrame(self.products)
        df.to_csv(filepath, index=False, encoding="utf-8")
        logger.success(f"Saved raw data to: {filepath}")
        return filepath
