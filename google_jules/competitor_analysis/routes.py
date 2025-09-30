from flask import render_template, request, flash, redirect, url_for
from . import competitor_analysis
import requests
from bs4 import BeautifulSoup

@competitor_analysis.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        competitor_url = request.form['competitor_url']

        try:
            response = requests.get(competitor_url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # This is a very generic scraper. A real implementation would need
            # specific selectors for the target site (e.g., Etsy).
            # For demonstration, we'll extract the title and count product-like divs.
            shop_name = soup.title.string if soup.title else "No title found"

            # A placeholder selector for product listings. This would need to be
            # customized for a specific platform like Etsy.
            products = soup.find_all('div', class_='product-listing-card')

            results = {
                "url": competitor_url,
                "shop_name": shop_name.strip(),
                "product_count": len(products)
            }

            return render_template('competitor_analysis_results.html', results=results)

        except requests.exceptions.RequestException as e:
            flash(f"Could not retrieve the URL: {e}", 'error')
            return redirect(url_for('competitor_analysis.index'))

    return render_template('competitor_tool.html')