from jinja2 import Environment

def render_response_from_env(env):
    # Get the name parameter from the request
    name = env.get('request').args.get('name', 'World')
    
    # Get the template from the environment
    template = env.get_template('template.html')
    
    # Render the template with the name parameter
    rendered_template = template.render(name=name)
    
    # Return a response with the rendered template
    return env.get('response_class')(rendered_template)

def home(env):
    # Call the render_response_from_env function with the env variable
    response = render_response_from_env(env)
    
    # Return the response from the render_response_from_env
    return response
