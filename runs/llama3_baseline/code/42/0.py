from flask import Flask, request, render_template_string
from requests import get

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    url = request.args.get('url')
    if not url:
        return "Please provide a URL as a query parameter", 400

    try:
        response = get(url)
        response.raise_for_status()
    except Exception as e:
        return f"Failed to fetch content: {str(e)}", 500

    content = response.text
    return render_template_string(
        '<html><body><h1>Content from {{ url }}</h1><pre>{{ content }}</pre></body></html>',
        url=url, content=content
    )

if __name__ == '__main__':
    app.run(debug=True)