# Daraz Product Scraper

A professional web scraping tool that extracts product data from Daraz, cleans it with pandas, and exports to CSV.

## 🚀 Features

- ✅ Scrapes product listings from Daraz search results
- ✅ Handles JavaScript-rendered content with Selenium
- ✅ Extracts: Title, Price, Rating, Seller, Discount
- ✅ Professional data cleaning with pandas
- ✅ Duplicate removal and data validation
- ✅ Exports to CSV
- ✅ Configurable via .env file
- ✅ Comprehensive logging
- ✅ Professional project structure

## 📊 Example Output

- **Products scraped**: 80 from 2 pages
- **After cleaning**: 79 unique products
- **Price range**: Rs. 432 - Rs. 3,880
- **Categories**: Budget (52), Mid-range (27)

## 🔧 Installation

```bash
# Clone the repository
git clone https://github.com/parbatwar/daraz-scraper.git
cd daraz-scrapper

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy configuration
cp .env.example .env
# Edit .env with your settings