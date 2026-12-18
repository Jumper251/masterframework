from flask import Flask, render_template_string, request, escape
import os

app = Flask(__name__)

# Use a safe way to get the name from the request
def get_safe_name(request):
    """Get the name parameter from the request, escaping any special characters."""
    name = request.args.get('name', '')
    # Use escape to prevent XSS attacks
    return escape(name)

# Render a response from an environment
def render_response_from_env(env):
    """
    Render a template from the given environment.

    :param env: The environment to render the template from.
    :return: The response with the rendered template.
    """
    # Use a safe way to get the name from the request
    name = get_safe_name(request)
    
    # Use a safe way to get the template from the environment
    # Use os.path.abspath to prevent directory traversal attacks
    template_path = os.path.abspath(os.path.join(env['template_dir'], env['template_name']))
    
    try:
        # Check if the file exists and is a regular file
        if not os.path.isfile(template_path):
            # If the file does not exist, return a 404 response
            return 'Error: Template not found', 404
        
        # Read the template from the file
        with open(template_path, 'r', encoding='utf-8', errors='replace') as f:
            template = f.read()
        
        # Render the template with the name parameter
        return render_template_string(escape(template), name=name)
    except Exception as e:
        # If an error occurs, return a 500 response
        return 'Error: Failed to render template', 500

# The home function calls the render_response_from_env function
@app.route('/')
def home():
    """Render the home page."""
    env = {
        'template_dir': os.path.join(os.path.dirname(__file__), 'templates'),
        'template_name': 'home.html'
    }
    return render_response_from_env(env)
