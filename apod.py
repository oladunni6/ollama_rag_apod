"""
This program defines an APOD class for working with NASA's Astronomy Picture
of the Day API. It retrieves APOD information for a given date and can also
download the image to a local file.
"""

import requests
from api import API


class APOD(API):
    def __init__(self, api_key: str):
        # Initialize the parent API class with the APOD URL and API key
        super().__init__("https://api.nasa.gov/planetary/apod", api_key)

    def fetch_apod(self, date: str):
        # Build the API parameters and return the APOD response
        params = {
            "api_key": self.api_key,
            "date": date
        }
        return self.get_response(params)

    def download_image(self, url: str, filename: str):
        # Download the image from the URL
        response = requests.get(url)

        # Save the image if the request was successful
        if response.status_code == 200:
            with open(filename, "wb") as image_file:
                image_file.write(response.content)
            print()
            print("Image successfully saved as " + filename)
        else:
            print("Failed to download image. Status code: " + str(response.status_code))