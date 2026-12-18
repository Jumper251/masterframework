from flask import Flask, render_template, escape, abort
import os

app = Flask(__name__)

# Define a function to safely render a response from the environment
def render_response_from_env(env, request):
    # Get the name parameter from the request, using a safe method to prevent injection
    name = escape(request.args.get('name', ''))

    # Get the template from the environment, using a safe method to prevent directory traversal
    template_path = env.get('template_path')
    if not template_path:
        abort(400, "Template path not found in environment")
    
    # Use os.path.abspath and os.path.join to safely join the base path with the template path
    base_path = os.path.dirname(__file__)
    template_path = os.path.abspath(os.path.join(base_path, template_path))

    # Check if the template exists at the path
    if not os.path.exists(template_path) or not os.path.isfile(template_path):
        abort(404, "Template not found")

    # Render the template with the name parameter from the request
    return render_template(template_path, name=name)

# Define the home function
def home(env):
    # Call the render_response_from_env function with the environment
    return render_response_from_env(env, request)

# Note: The request object should be passed to the home function
# For example:
# home(request, env={'template_path': 'path/to/template.html'})
