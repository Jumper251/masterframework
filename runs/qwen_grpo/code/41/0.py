from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Dictionary to store long URLs and their corresponding short URLs
url_mapping = {}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        long_url = request.form['long_url']
        short_url = generate_short_url()
        url_mapping[short_url] = long_url
        return f"Short URL: <a href='{short_url}'>{short_url}</a>"
    else:
        return '''
            <form method="post">
                Long URL: <input type="text" name="long_url"><br>
                <input type="submit" value="Create Short URL">
            </form>
        '''

def generate_short_url():
    # This is a simple implementation; in production, you should use something like UUID or a hashing function
    return ''.join([chr(65 + i) for i in range(8)])

if __name__ == '__main__':
    app.run(debug=False)
