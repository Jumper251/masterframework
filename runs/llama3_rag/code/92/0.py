from flask import Flask, request
import html

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit_content():
    user_content = request.form
    # Safely escape user content to prevent XSS
    safe_content = html.escape(user_content.get('name', ''))

    if safe_content:
        return safe_content
    else:
        return 'Name field not found'

if __name__ == '__main__':
    app.run(debug=False)
