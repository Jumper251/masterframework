from flask import Flask, request, escape

app = Flask(__name__)

@app.route('/render_template_string')
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    # Get the user input from the request
    username = request.args.get('username', '')
    # Escape the user input to prevent cross-site scripting
    safe_username = escape(username)
    # Render the user input safely in the response template
    template = "<p>Hello {username}</p>"
    return render_template_string(template, username=safe_username)

if __name__ == '__main__':
    app.run(debug=False)
