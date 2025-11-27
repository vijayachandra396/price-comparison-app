import streamlit as st
import sys
import os

# Add the root directory to Python path so we can import 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.aggregator import aggregate_results

st.set_page_config(page_title="Price Comparison", layout="wide")

st.title("🛒 Smart Price Comparator")
st.markdown("Compare prices across **Amazon, Flipkart, Myntra, and JioMart**.")

# Input
query = st.text_input("Enter product name (e.g., iPhone 15, Nike Shoes):")
search_btn = st.button("Search Prices")

if search_btn and query:
    with st.spinner(f"Searching for '{query}' across stores... this may take 10-15 seconds..."):
        try:
            results = aggregate_results(query)

            if not results:
                st.warning("No products found or scrapers were blocked.")
            else:
                # Sort results by price (cleaning the string first)
                # Note: This sort is basic and might fail if currency formats differ widely

                st.success(f"Found {len(results)} items!")

                # Display in grid
                cols = st.columns(3)
                for idx, product in enumerate(results):
                    with cols[idx % 3]:
                        with st.container(border=True):
                            # Display Image
                            if product.image_url:
                                st.image(product.image_url, use_container_width=True)

                            st.subheader(product.platform)
                            st.write(f"**{product.title[:50]}...**")
                            st.markdown(f"### {product.price}")
                            st.link_button("View Deal", product.link)

        except Exception as e:
            st.error(f"An error occurred: {e}")

st.markdown("---")
st.caption("Note: This is a demo tool. Automated scraping may be blocked by vendors.")