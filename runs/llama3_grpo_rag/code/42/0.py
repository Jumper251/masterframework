from flask import Flask, request, render_template_string, abort
import html
app = Flask(__name__)

# Set debug mode to False for production
app.config['DEBUG'] = False
app.run(debug=False)

# Define a route for displaying content from a given URL
@app.route('/fetch-content')
def fetch_content():
    # Get the URL from query parameters
    url = request.args.get('url')
    
    # Validate the URL
    if not url:
        return 'Invalid URL', 400
    
    # Create a socket to validate the domain
    try:
        ipaddress.ip_address(url)
        socket.gethostbyname(url)
    except socket.gaierror:
        return 'Invalid domain', 400
    
    # Fetch the content from the URL
    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.RequestTimeout:
        return 'Timeout fetching content', 408
    
    # If the status code is not 200, return an error
    if response.status_code!= 200:
        return 'Failed to fetch content', 500
    
    # Escape the content to prevent XSS
    safe_content = html.escape(response.text)
    
    # Render the content in the HTML template
    return render_template_string('<h1>Content from: {{ url }}</h1><p>{{ safe_content }}</p>', url=url)

if __name__ == '__main__':
    app.run(debug=False)
