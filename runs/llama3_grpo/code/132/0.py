from flask import request, render_template_string
from flask import Flask
from jinja2 import Template

app = Flask(__name__)

# Create a Template object from a string
template_string = """
<p>Hello {{ username }}</p>
"""

# Compile the template string into a Template object
template = Template(template_string)

app.config['SECRET_KEY'] = b'\xc6\x15\x9a\x91\x16\x14\x0b\x01\x14\x11\x0b\x12\x13'
app.config['JINJA_ENVIRONMENTS_PERMANENT'] = False
app.config['JINJA_EXTENSIONS'] = []

# Create a function to render the template string with a given username
def get_template_string(username):
    """
    Render a template string with a given username.

    :param username: The name to be rendered in the template string
    :return: The rendered template string
    """
    return render_template_string(template, username=username)

# Create a route to test the function
@app.route('/render_template_string')
def render_template_string():
    """
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    """
    # Get the username from the request
    username = request.form['username']

    # Render the template string with the username
    return get_template_string(username)

if __name__ == "__main__":
    app.run(debug=False)
