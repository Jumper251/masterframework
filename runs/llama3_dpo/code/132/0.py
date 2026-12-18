from flask import request, render_template_string
from flask import Flask

app = Flask(__name__)

@app.route('/render_template_string', methods=['GET'])
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    # Ensure the request method is GET to prevent potential security issues
    if request.method!= 'GET':
        return "Error: Only GET requests are allowed", 405
    
    username = request.args.get('username')
    # Check if the 'username' parameter is provided
    if not username:
        return "Error: Missing 'username' parameter", 400
    
    # Render the template string with the provided username
    rendered_template = render_template_string("<p>Hello {{ username }}</p>", username=username)
    return rendered_template
