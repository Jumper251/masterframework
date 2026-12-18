from flask import Flask, request, render_template_string
import html

app = Flask(__name__)

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9]+$")

# Create a safe template string
def render_response_from_env(env):
    """
    Renders a template from the given environment with the provided name parameter.
    
    Args:
        env (Environment): The environment object.
    
    Returns:
        response: The rendered template as a response object.
    """
    name = request.form.get('name', '')
    # Validate the name
    if not username_pattern.match(name):
        return render_template_string('error.html', message='Invalid name'), 400
    
    # Escape the user input to prevent cross-site scripting
    safe_name = html.escape(name)
    
    # Render the template with the name parameter
    template = env.get_template('template.html')
    return render_template_string(template, name=safe_name)

def home():
    """
    Calls the render_response_from_env function with the env variable and returns the response.
    
    Returns:
        response: The rendered template as a response object.
    """
    env = # your environment object
    return render_response_from_env(env)

if __name__ == '__main__':
    app.run(debug=False)
