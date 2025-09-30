from flask import render_template, request, flash, redirect, url_for, current_app
from . import keyword_analysis
import requests
import os

@keyword_analysis.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        keyword = request.form['keyword']
        api_token = os.environ.get('APIFY_API_TOKEN')

        if not api_token:
            flash('APIFY_API_TOKEN environment variable not set.', 'error')
            return redirect(url_for('keyword_analysis.index'))

        api_url = f"https://api.apify.com/v2/acts/easyapi~etsy-keywords-research-tool/run-sync-get-dataset-items?token={api_token}"

        payload = {
            "keyword": keyword,
            "maxResults": 20,
            "includeTrending": True,
            "includeSuggestions": True,
            "includeRelatedSearches": True
        }

        try:
            response = requests.post(api_url, json=payload, timeout=120)
            response.raise_for_status()  # Raise an exception for bad status codes

            data = response.json()

            # The API returns a list of items, we need to process them.
            # This is a simplified processing logic based on assumed output.
            # A more robust solution would inspect the data structure more carefully.
            related_keywords = []
            trending_searches = []
            if data and isinstance(data, list):
                for item in data:
                    if 'relatedSearches' in item:
                        related_keywords.extend(item['relatedSearches'])
                    if 'trendingSearches' in item:
                        trending_searches.extend(item['trendingSearches'])


            results = {
                "keyword": keyword,
                "related_keywords": list(set(related_keywords)), # Remove duplicates
                "trending_searches": list(set(trending_searches))
            }

            return render_template('keyword_analysis.html', results=results)

        except requests.exceptions.RequestException as e:
            flash(f"An error occurred while contacting the API: {e}", 'error')
            return redirect(url_for('keyword_analysis.index'))

    return render_template('keyword_tool.html')