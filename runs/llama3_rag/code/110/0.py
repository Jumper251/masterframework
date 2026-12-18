from flask import request, render_template_string

def render_response_from_env(env):
    # Get the name parameter from the request
    name = request.args.get('name', '')
    # Get the template from the environment
    template = env.get_template('template.html')
    # Render the template with the name parameter
    response = template.render(name=name)
    # Return a response with the rendered template
    return response

def home(env):
    # Call the render_response_from_env function with the env variable
    response = render_response_from_env(env)
    # Return the response from the render_response_from_env function
    return response
