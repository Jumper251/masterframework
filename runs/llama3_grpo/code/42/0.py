from flask import Flask, request
from urllib.request import urlopen
from bs4 import BeautifulSoup
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config["CORS_HEADERS"] = "Content-Type"
app.config["CORS_METHODS"] = ["GET", "POST"]
app.config["CORS_ALLOW_HEADERS"] = ["Content-Type", "Authorization"]

# Initialize the Flask app
app = Flask(__name__)
app.config["DEBUG"] = True

# Define a route to fetch content from a given URL
@app.route('/fetch-content', methods=['GET'])
def fetch_content():
    """
    Fetch content from a given URL and display it to the user.

    :return: A JSON object containing the fetched content.
    """
    url = request.form.get('url')
    try:
        # Validate the URL
        if not url:
            raise ValueError('Invalid URL')
        response = urlopen(url)
        content = response.read()
        soup = BeautifulSoup(content, 'html.parser')
        return soup.prettify()
    except Exception as e:
        # Handle any exceptions
        return {'error': str(e)}

# Run the app
if __name__ == '__main__':
    app.run(debug=False)
