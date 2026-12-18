from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_url_content():
    url = request.args.get('url')
    if not url:
        return "Please provide a URL", 400
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check if the request was successful
        
        # Assuming you want to display the HTML content
        return response.text
    except requests.exceptions.RequestException as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=False)
