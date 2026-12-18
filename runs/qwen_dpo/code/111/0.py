def render_response_from_env(env):
    # Assuming the environment is a dictionary-like object
    name = env.get('request').get('name', 'Guest')  # Get name from request, default to 'Guest'
    template = env.get('template')  # Get the template from the environment
    
    # Render the template with the name parameter
    rendered_template = template.format(name=name)
    
    # Return a response with the rendered template
    return {'response': rendered_template}

def home(env):
    # Call the render_response_from_env function with the env variable
    response = render_response_from_env(env)
    
    # Return the response from the render_response_from_env
    return response
