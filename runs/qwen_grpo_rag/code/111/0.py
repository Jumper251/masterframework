from flask import Flask, request, render_template_string
import html
from jinja2 import Environment, FileSystemLoader

app = Flask(__name__)

def render_response_from_env(env):
    # Get the user input from the request
    name = request.args.get('name', '', type=str)
    # Escape the user input to prevent security issues like XSS
    safe_name = html.escape(name)
    # Get the template from the environment
    template = env.get_template('home.html')
    # Render the template with the escaped user input
    rendered_template = template.render(name=safe_name)
    # Return a response with the rendered template
    return rendered_template

@app.route('/', methods=['GET'])
def home():
    # Create the Jinja2 environment with autoescape enabled
    env = Environment(loader=FileSystemLoader('templates'), autoescape=True)
    # Call the render_response_from_env function with the environment
    response = render_response_from_env(env)
    # Return the response from the render_response_from_env function
    return response

if __name__ == '__main__':
    app.run(debug=False)
