from bs4 import BeautifulSoup
from app.models import Product
from app.scrapers.utils import get_driver
import time


def scrape_myntra(query):
    products = []
    url = f"https://www.myntra.com/{query}"
    driver = get_driver()

    try:
        driver.get(url)
        time.sleep(3)  # Myntra is heavy on JS
        soup = BeautifulSoup(driver.page_source, 'lxml')

        results = soup.find_all('li', class_='product-base')

        for item in results[:3]:
            try:
                title = item.find('h4', class_='product-product').text
                price = item.find('div', class_='product-price').find('span', class_='product-discountedPrice').text
                link = "https://www.myntra.com/" + item.find('a')['href']
                img = item.find('img')['src']

                products.append(Product(title, price, "Myntra", link, img))
            except Exception:
                continue
    finally:
        driver.quit()

    return products