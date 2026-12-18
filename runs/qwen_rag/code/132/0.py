from flask import request, render_template_string
from flask import Flask

app = Flask(__name__)

@app.route('/render_template_string')
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    # Get the username from the query parameters
    username = request.args.get('username', '')
    # Escape the username to prevent XSS attacks
    safe_username = html.escape(username)
    # Render the template string with the safe username
    template = "<p>Hello {username}</p>"
    return render_template_string(template, username=safe_username)

if __name__ == '__main__':
    app.run(debug=False)
