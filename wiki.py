"""
This program retrieves a Wikipedia summary for a search term. It searches
Wikipedia, uses the first result, writes the required output to the results
file, and returns the summary text.
"""

import wikipedia
import warnings

warnings.filterwarnings('ignore')


def fetch_wikipedia_summary(query_term, file):
    try:
        # Replace spaces with underscores before searching
        formatted_term = query_term.replace(" ", "_")

        # Search Wikipedia for the formatted term
        results = wikipedia.search(formatted_term)

        # If no results are found, write the message and return None
        if len(results) == 0:
            file.write("No articles found for '" + query_term + "'\n")
            return None

        # Use only the first result from the search
        first_result = results[0]

        # Retrieve the summary for the first result
        query_summary = wikipedia.summary(first_result)

        # Write the search and summary output to the file
        file.write("Searching Wikipedia for '" + query_term + "'...\n")
        file.write("Summary of '" + first_result + "':\n")
        file.write(query_summary + "\n\n")

        return query_summary

    except:
        # Write the error message if something goes wrong
        file.write("An issue occurred retrieving information for '" + query_term + "'.\n\n")
        return None