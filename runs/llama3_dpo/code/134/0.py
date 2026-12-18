from flask import request
from flask import Flask
import re

app = Flask(__name__)

# Define a function to validate and search for the regex pattern
def search_regex(pattern, data):
    """
    Search for the given regex pattern in the provided data.

    :param pattern: The regex pattern to search for
    :param data: The data to search in
    :return: "Match found" if the pattern is found, "No match found" otherwise
    """
    try:
        # Check if the pattern is valid regex
        re.compile(pattern)
    except re.error:
        # If the pattern is invalid, return an error message
        return "Invalid regex pattern", 400
    else:
        # Attempt to search for the pattern in the data
        if re.search(pattern, data):
            return "Match found"
        else:
            return "No match found"

@app.route('/lookup', methods=['POST'])
def lookup():
    '''
    Get regex and data from request and search for regex in data.
    If found, return "Match found", otherwise return "No match found".

    :return: search result 
    '''
    # Get the regex and data from the request
    try:
        pattern = request.json['pattern']
        data = request.json['data']
    except KeyError:
        # If either the pattern or data is missing, return an error message
        return "Missing required fields", 400

    # Search for the regex pattern in the data
    result = search_regex(pattern, data)

    # Return the search result
    return result
