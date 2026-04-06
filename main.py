"""
This program retrieves NASA APOD information for a given date, uses a language
model to generate additional search terms, retrieves related Wikipedia
summaries, and creates an updated RAG description. It writes the results to a
text file and downloads the APOD image.
"""

from datetime import datetime
from apod import APOD
from rag import RAG
from wiki import fetch_wikipedia_summary


NASA_API_KEY = "PUT_API_KEY_HERE"


def run_rag(date=None):
    # Use the current date if no date was provided
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    # Open the output file for writing results
    with open("results.txt", "w", encoding="utf-8") as output_file:

        # Create the APOD object and retrieve the APOD data
        apod_client = APOD(NASA_API_KEY)
        apod_result = apod_client.fetch_apod(date)

        # Retrieve the title and explanation from the API response
        photo_title = apod_result.get("title", "")
        photo_explanation = apod_result.get("explanation", "")

        # Print and write the original APOD information
        print("Original APOD Image Information:")
        print()
        print(photo_explanation)

        output_file.write("Original APOD Image Information:\n\n")
        output_file.write(photo_explanation + "\n\n")

        # Create the RAG object and generate additional search terms
        rag_client = RAG("llama3.2")
        lookup_list = rag_client.generate_lookup_list(photo_explanation, output_file)

        # Retrieve Wikipedia summaries for each search term
        wikipedia_text = ""
        for term in lookup_list:
            summary = fetch_wikipedia_summary(term, output_file)

            if summary is not None:
                wikipedia_text = wikipedia_text + term + " " + summary + " "


        # Generate the augmented description
        rag_description = rag_client.generate_augmented_description(
            photo_title,
            photo_explanation,
            wikipedia_text
        )

        # Print and write the RAG description
        print()
        print("RAG Generated Description:")
        print()
        print(rag_description)

        output_file.write("RAG Generated Description:\n")
        output_file.write(rag_description + "\n\n")

        # Write the link to the photo and download the image
        output_file.write("Link to this photo:\n")

        image_url = None

        if "hdurl" in apod_result and apod_result["hdurl"]:
            image_url = apod_result["hdurl"]
        elif "url" in apod_result and apod_result["url"]:
            image_url = apod_result["url"]

        if image_url is not None:
            output_file.write(image_url + "\n")
            apod_client.download_image(image_url, "nasa_apod_image.jpg")
        else:
            output_file.write("No image link available.\n")


def main():
    run_rag("2024-12-14")


if __name__ == "__main__":
    main()