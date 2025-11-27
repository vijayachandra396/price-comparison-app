from bs4 import BeautifulSoup
from app.models import Product
from app.scrapers.utils import get_driver
import time


def scrape_jiomart(query):
    products = []
    # JioMart search URL
    url = f"https://www.jiomart.com/search/{query}"
    driver = get_driver()

    try:
        driver.get(url)
        time.sleep(2)
        soup = BeautifulSoup(driver.page_source, 'lxml')

        # JioMart class names change often, ensure these exist on the site
        results = soup.find_all('div', class_='plp-card-details-container')

        for item in results[:3]:
            try:
                name_tag = item.find('div', class_='plp-card-details-name')
                title = name_tag.text.strip() if name_tag else "Unknown"

                price_tag = item.find('span', class_='jm-heading-xxs')
                price = price_tag.text.strip() if price_tag else "N/A"

                link = "https://www.jiomart.com"
                img = ""

                products.append(Product(title, price, "JioMart", link, img))
            except Exception:
                continue
    except Exception as e:
        print(f"JioMart Error: {e}")
    finally:
        driver.quit()

    return products