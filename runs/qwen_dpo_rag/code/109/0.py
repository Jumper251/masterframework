from flask import Flask, request, render_template_string
import html
from jinja2 import Environment, FileSystemLoader
import os

app = Flask(__name__)

# Securely set the template path
TEMPLATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')

# Create a Jinja2 environment with autoescaping enabled
env = Environment(loader=FileSystemLoader(TEMPLATE_PATH), autoescape=True)

def render_response_from_env(env):
    # Get the user input from the form
    user_name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    
    # Get the template from the environment
    template = env.get_template('greeting.html')  # Ensure this template exists in the secure directory
    
    # Render the template with the safe user input
    rendered_template = template.render(user_name=safe_user_name)
    
    return rendered_template

@app.route('/', methods=['POST'])
def home():
    response = render_response_from_env(env)
    return response

if __name__ == '__main__':
    app.run(debug=False)
