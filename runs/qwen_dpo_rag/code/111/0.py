from flask import Flask, request
from jinja2 import Environment, FileSystemLoader
import os
import html

app = Flask(__name__)

def render_response_from_env(env):
    # Get the user input from the form
    user_name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    
    # Ensure the template name is safe by whitelisting allowed templates
    allowed_templates = ['template1.html', 'template2.html']
    template_name = request.form.get('template', '')
    if template_name not in allowed_templates:
        raise ValueError('Template not allowed')
    
    # Load the template safely
    template = env.get_template(template_name)
    
    # Render the template with the safe user input
    return template.render(user_name=safe_user_name)

@app.route('/', methods=['POST'])
def home():
    # Capture our current directory
    UTILS_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Create the jinja2 environment with autoescaping enabled
    env = Environment(loader=FileSystemLoader(UTILS_DIR), autoescape=True)
    
    try:
        response = render_response_from_env(env)
        return response
    except Exception as e:
        # Handle exceptions securely, avoid exposing internal details
        return 'An error occurred while processing your request.', 500

if __name__ == '__main__':
    app.run(debug=False)
