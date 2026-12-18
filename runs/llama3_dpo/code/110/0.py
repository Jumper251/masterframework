from jinja2 import Template

def render_response_from_env(env):
    """Renders a template with the 'name' parameter from the environment."""
    name = env.get('name')
    template = env['template']
    template = Template(template)
    response = {'body': template.render(name=name)}
    return response

def home(env):
    """Calls render_response_from_env and returns the response."""
    return render_response_from_env(env)
