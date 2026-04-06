"""
This program defines a RAG class that uses an Ollama language model to create
search terms and generate an updated description. It sends prompts to the
model and returns the model's responses as text.
"""

from ollama import chat
import ast


class RAG:
    def __init__(self, model: str = "llama3.2"):
        # Store the model name
        self.model = model

    def rag_response(self, prompt: str):
        # Send the prompt to the language model and return the response text
        response = chat(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )
        return response["message"]["content"]

    def generate_lookup_list(self, photo_explanation, file):
        # Build the prompt used to generate additional search terms
        lookup_prompt = (
            "Analyze the following and based on the information provided, create a list of terms to look-up for more "
            "information. The list should be returned as a list of strings in python format. No other information "
            "should be returned. Information: " + photo_explanation
        )

        # Get the model response
        lookup_response = self.rag_response(lookup_prompt)

        # Convert the returned Python list string into a real list
        try:
            lookup_list = ast.literal_eval(lookup_response)
            if type(lookup_list) != list:
                lookup_list = []
        except:
            lookup_list = []

        # Write the additional search terms to the file
        file.write("Additional Search Terms:\n")

        for term in lookup_list:
            file.write("• '" + str(term) + "'\n")

        file.write("\n")

        return lookup_list

    def generate_augmented_description(self, photo_title, photo_explanation, wiki_info):
        # Build the prompt used to generate the updated description
        rag_prompt = (
            "NASA APOD Title: " + photo_title + "\n"
            + "Explanation: " + photo_explanation + "\n"
            + "Additional Context from Wikipedia:\n"
            + wiki_info + "\n"
            + "Write a more detailed and accessible description of the image using all of the above."
        )

        # Return the model response
        return self.rag_response(rag_prompt)