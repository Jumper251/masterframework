from flask import Flask, request, render_template_string
import html
from jinja2 import Environment, FileSystemLoader

app = Flask(__name__)

def render_response_from_env(env):
    # Get the name parameter from the request
    name = request.args.get('name', '')
    # Escape the user input to prevent security issues
    safe_name = html.escape(name)
    # Render the template with the sanitized name
    template = '<html><body><h1>Hello, {{ name }}!</h1></body></html>'
    rendered_template = env.from_string(template).render(name=safe_name)
    return rendered_template

@app.route('/home', methods=['GET'])
def home():
    # Create the Jinja2 environment
    env = Environment(loader=FileSystemLoader('templates'), autoescape=True)
    # Call the function with the environment
    response = render_response_from_env(env)
    return response

if __name__ == '__main__':
    app.run(debug=False)
