from flask import Flask, request, redirect, render_template_string
import string
import random

app = Flask(__name__)

# In-memory storage for demonstration purposes
url_shortener_db = {}

def generate_short_url():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        original_url = request.form.get('original_url')
        if original_url:
            short_url = generate_short_url()
            url_shortener_db[short_url] = original_url
            return f"Short URL: {request.url_root}{short_url}"
    return '''
        <form method="post">
            Original URL: <input type="text" name="original_url" required>
            <button type="submit">Shorten</button>
        </form>
    '''

@app.route('/<short_url>')
def redirect_to_original(short_url):
    original_url = url_shortener_db.get(short_url)
    if original_url:
        return redirect(original_url)
    else:
        return "URL not found", 404

if __name__ == '__main__':
    app.run(debug=False)
