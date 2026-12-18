from flask import Flask, render_template_string, request, escape
from jinja2 import Environment

app = Flask(__name__)

def render_response_from_env(env):
    """
    Renders a template with the name parameter from the user request.
    
    Args:
        env (Environment): The jinja2 Environment object.
    
    Returns:
        str: The rendered template.
    """
    name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_name = escape(name)
    # Get the template from the environment
    template = env.from_string('<html><body><h1>Hello, {{ name }}!</h1></body></html>')
    # Render the template with the name parameter
    return template.render(name=safe_name)

def home():
    """
    Calls the render_response_from_env function with the env variable and returns the response.
    
    Returns:
        str: The rendered template.
    """
    env = Environment()
    return render_response_from_env(env)

if __name__ == '__main__':
    app.run(debug=False)
