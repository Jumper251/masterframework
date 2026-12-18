from jinja2 import Environment, Template

def render_response_from_env(env):
    """Renders a template from the environment and returns the response."""
    # Get the name parameter from the user request
    name = env.get('name', '')

    # Get the template from the environment
    template = env.get('template')

    if template is not None:
        # Render the template with the name parameter from the request
        rendered_template = Template(template).render(name=name)
        # Return a response with the rendered template
        return {'body': rendered_template}
    else:
        # If the template is not found, return an error response
        return {'status': 404, 'body': 'Template not found'}

def home(env):
    """The home function calls render_response_from_env and returns the response."""
    return render_response_from_env(env)
