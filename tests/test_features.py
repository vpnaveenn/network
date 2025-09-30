import unittest
from unittest.mock import patch
import pandas as pd
from datetime import datetime
from google_jules import create_app
import requests

class FeaturesTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing forms
        self.client = self.app.test_client()

    def tearDown(self):
        pass

    @patch('google_jules.trends.routes.TrendReq')
    def test_trends_page(self, mock_trend_req):
        # Configure the mock
        mock_pytrends_instance = mock_trend_req.return_value
        keyword = 'testing'
        dates = pd.to_datetime([datetime(2023, 1, 1), datetime(2023, 1, 2)])
        mock_df = pd.DataFrame({keyword: [50, 55]}, index=dates)
        mock_pytrends_instance.interest_over_time.return_value = mock_df

        # Make the request
        response = self.client.post('/trends/', data={'keyword': keyword}, follow_redirects=True)

        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Google Trends for "testing"', response.data)
        self.assertIn(b'trendsChart', response.data)
        mock_trend_req.assert_called_once_with(hl='en-US', tz=360)
        mock_pytrends_instance.build_payload.assert_called_once_with([keyword], cat=0, timeframe='today 5-y', geo='', gprop='')
        mock_pytrends_instance.interest_over_time.assert_called_once()

    @patch('google_jules.keyword_analysis.routes.requests.post')
    @patch.dict('os.environ', {'APIFY_API_TOKEN': 'test_token'})
    def test_keyword_analysis_page_success(self, mock_post):
        # Configure the mock for a successful API call
        mock_response = unittest.mock.Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"relatedSearches": ["cat shirt", "cat toy"], "trendingSearches": ["funny cat videos"]}
        ]
        mock_post.return_value = mock_response

        # Test GET request
        response = self.client.get('/keyword-analysis/', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Keyword Analysis Tool', response.data)

        # Test POST request
        response = self.client.post('/keyword-analysis/', data={'keyword': 'cat'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Analysis for "cat"', response.data)
        self.assertIn(b'cat shirt', response.data)
        self.assertIn(b'funny cat videos', response.data)

    @patch.dict('os.environ', {}, clear=True)
    def test_keyword_analysis_no_api_token(self):
        # Test POST request without API token
        response = self.client.post('/keyword-analysis/', data={'keyword': 'cat'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'APIFY_API_TOKEN environment variable not set.', response.data)

    @patch('google_jules.competitor_analysis.routes.requests.get')
    def test_competitor_analysis_page_success(self, mock_get):
        # Configure the mock for a successful request
        mock_response = unittest.mock.Mock()
        mock_response.status_code = 200
        mock_response.content = b'<html><head><title>Test Shop</title></head><body><div class="product-listing-card"></div><div class="product-listing-card"></div></body></html>'
        mock_get.return_value = mock_response

        # Test POST request
        response = self.client.post('/competitor-analysis/', data={'competitor_url': 'https://example.com'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Analysis for https://example.com', response.data)
        self.assertIn(b'Shop Name: Test Shop', response.data)
        self.assertIn(b'Estimated Product Count:', response.data)
        self.assertIn(b'<p>2</p>', response.data)

    @patch('google_jules.competitor_analysis.routes.requests.get')
    def test_competitor_analysis_page_failure(self, mock_get):
        # Configure the mock for a failed request
        mock_get.side_effect = requests.exceptions.RequestException("Failed to connect")

        # Test POST request
        response = self.client.post('/competitor-analysis/', data={'competitor_url': 'https://example.com'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Could not retrieve the URL: Failed to connect', response.data)

    def test_niche_assistant_page(self):
        response = self.client.get('/niche-assistant/', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Niche Selection Assistant', response.data)

        response = self.client.post('/niche-assistant/', data={'interests': 'gamers'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Niche Recommendations for "gamers"', response.data)

if __name__ == '__main__':
    unittest.main()