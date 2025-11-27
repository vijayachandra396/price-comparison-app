from bs4 import BeautifulSoup
from app.models import Product
from app.scrapers.utils import get_driver
import time


def scrape_flipkart(query):
    products = []
    url = f"https://www.flipkart.com/search?q={query}"
    driver = get_driver()

    try:
        driver.get(url)
        time.sleep(2)
        soup = BeautifulSoup(driver.page_source, 'lxml')

        # Flipkart often changes class names.
        # Common containers: div._1AtVbE (grid) or div._13oc-S (list)
        results = soup.find_all('div', class_='_1AtVbE')

        for item in results:
            if len(products) >= 3: break
            try:
                # Logic for Grid View items
                title_elem = item.find('div', class_='_4rR01T') or item.find('a', class_='s1Q9rs')
                if not title_elem: continue

                title = title_elem.text.strip()
                price_elem = item.find('div', class_='_30jeq3')
                price = price_elem.text if price_elem else "N/A"
                link = "https://www.flipkart.com" + item.find('a')['href']
                img_tag = item.find('img', class_='_396cs4')
                img = img_tag['src'] if img_tag else ""

                products.append(Product(title, price, "Flipkart", link, img))
            except Exception:
                continue
    finally:
        driver.quit()

    return products