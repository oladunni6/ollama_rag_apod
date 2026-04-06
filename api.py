"""
This program defines a general API class that sends GET requests and returns
JSON data. It stores a base URL and an optional API key so child classes can
reuse the request logic.
"""

import requests


class API:
    def __init__(self, base_url: str, api_key=None):
        # Store the base URL and optional API key
        self.base_url = base_url
        self.api_key = api_key

    def get_response(self, params):
        # Send a GET request and return the JSON response
        response = requests.get(self.base_url, params=params)
        return response.json()