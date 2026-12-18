from flask import request, render_template_string
from flask import Flask
from markupsafe import escape

app = Flask(__name__)

@app.route('/render_template_string', methods=['GET'])
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    # Retrieve username from request
    username = request.args.get('username', '')
    # Securely escape the username to prevent XSS
    safe_username = escape(username)
    # Render the username in the template string
    template = '<p>Hello {username}</p>'
    return render_template_string(template, username=safe_username)

if __name__ == '__main__':
    app.run(debug=False)
