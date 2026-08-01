import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from flask_app.app import app

class TestFlaskApp(unittest.TestCase):
    def setUp(self):
        """Runs before Every test method - sets up a fresh test client"""
        self.client = app.test_client()
        self.client.testing = True

    def test_home_page_loads(self):
        """Check  the home route returns 200 OK"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_predict_endpoint_returns_prediction(self):
        """Check /predict returns a valid result for real input"""
        response = self.client.post('/predict', data = dict(text = "I love this movie"))
        self.assertEqual(response.status_code, 200)
        # Check the response actually contains a rendered result
        self.assertTrue(
            b'Positive' in response.data or b'Negative' in response.data,
            "Response should contain either 'Positive' or 'Negative'"
        )

if __name__ == "__main__":
    unittest.main()