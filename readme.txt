Approach 
api.py
I first created a class called API to handle general API requests. The constructor accepts a base URL and an optional API key, and stores them as instance variables so they can be reused in other methods.
I then created a method called get_response which takes query parameters as input, sends a GET request using the requests library, and returns the JSON response. 
This allows other classes to reuse this method for different APIs.

apod.py
I created a class called APOD that extends the API class so it can reuse the request functionality. In the constructor. 
I passed the NASA APOD base URL and API key to the parent class.
I then created a method called fetch_apod which takes a date string, builds the request parameters, and returns the APOD JSON response.
I also created a method called download_image which takes an image URL and filename, sends a request to retrieve the image, and saves it locally if the request is successful. \
If the request fails, it prints an error message with the status code.

wiki.py
I created a function called fetch_wikipedia_summary which takes a search term and a file as input. 
I first replaced spaces in the search term with underscores so it can be used in the Wikipedia search.
I then used the wikipedia.search method to retrieve possible matches. If no results are found, I wrote a message to the file and returned None.
If results are found, I selected the first result and retrieved its summary using wikipedia.summary. I then wrote both the search message and summary to the file and returned the summary.
If any error occurs, I handled it using a try and except block and wrote an error message to the file.

rag.py
I created a class called RAG to handle interactions with the language model using Ollama. The constructor accepts the model name and stores it as an instance variable.
I then created a method called rag_response which sends a prompt to the model using the chat function and returns the generated response.
Next, I created a method called generate_lookup_list which builds a prompt using the APOD explanation and sends it to the model. 
I converted the returned string into a Python list and wrote each term to the results file using a loop.
I also created a method called generate_augmented_description which builds a second prompt using the APOD title, explanation, and Wikipedia summaries. 
It sends this prompt to the model and returns the generated description.


main.py
I created a function called run_rag which takes an optional date argument. If no date is provided, I used datetime to get the current date.
Inside this function, I opened a file called results.txt for writing. I then created an APOD object and retrieved the APOD data for the given date. 
I extracted the title and explanation and printed and wrote the explanation to the file.
Next, I created a RAG object and generated a list of lookup terms. For each term, I called the Wikipedia function to retrieve summaries and combined them into a single string.
I then passed the APOD information and Wikipedia summaries to the RAG model to generate a more detailed description. I printed and wrote this result to the file.
Finally, I retrieved the image URL, wrote it to the file, and used the APOD class to download the image.
I also created a main function that calls run_rag with the required date, and used the if name == "main": statement to run the program.
