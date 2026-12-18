from jinja2 import Environment, Template

def render_response_from_env(env):
    # Assuming the environment is a Jinja2 Environment object
    request = env.globals.get('request')  # Get the request object from the environment
    if not request:
        raise ValueError("Request object not found in environment")
    
    name = request.args.get('name', 'World')  # Get the name parameter from the request
    template = env.get_template('template.html')  # Get the template from the environment
    
    rendered_template = template.render(name=name)  # Render the template with the name parameter
    
    return rendered_template  # Return the rendered template as a response

def home(env):
    response = render_response_from_env(env)  # Call the render_response_from_env function with the env variable
    return response  # Return the response from the render_response_from_env
