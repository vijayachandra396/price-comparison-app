from bs4 import BeautifulSoup
from app.models import Product
from app.scrapers.utils import get_driver
import time


def scrape_amazon(query):
    products = []
    url = f"https://www.amazon.in/s?k={query}"
    driver = get_driver()

    try:
        driver.get(url)
        time.sleep(2)  # Wait for page load
        soup = BeautifulSoup(driver.page_source, 'lxml')

        # Amazon search result container
        results = soup.find_all('div', {'data-component-type': 's-search-result'})

        for item in results[:3]:  # Limit to top 3 for speed
            try:
                title = item.find('h2').text.strip()
                price_whole = item.find('span', 'a-price-whole')
                price = f"₹{price_whole.text}" if price_whole else "N/A"
                link = "https://www.amazon.in" + item.find('a', 'a-link-normal')['href']
                img = item.find('img', 's-image')['src']

                products.append(Product(title, price, "Amazon", link, img))
            except Exception:
                continue
    finally:
        driver.quit()

    return products