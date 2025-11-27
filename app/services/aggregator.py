import concurrent.futures
from app.scrapers.amazon import scrape_amazon
from app.scrapers.flipkart import scrape_flipkart
from app.scrapers.myntra import scrape_myntra
from app.scrapers.jiomart import scrape_jiomart


def aggregate_results(query):
    # Determine which scrapers to use based on query category?
    # For now, we run all.

    all_products = []

    # We use a ThreadPool to run scrapers simultaneously to save time
    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = [
            executor.submit(scrape_amazon, query),
            executor.submit(scrape_flipkart, query),
            executor.submit(scrape_myntra, query),
            executor.submit(scrape_jiomart, query)
        ]

        for future in concurrent.futures.as_completed(futures):
            try:
                data = future.result()
                all_products.extend(data)
            except Exception as e:
                print(f"Error in a scraper: {e}")

    return all_products