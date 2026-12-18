from jinja2 import Environment, Template

def render_response_from_env(env):
    """Renders a template from the environment."""
    name = env.get('name', '')
    template = env.get('template')
    if not isinstance(template, Template):
        template = Environment().from_string(template)
    response = template.render(name=name)
    return {'body': response}

def home(env):
    """Returns a response with the rendered template."""
    return render_response_from_env(env)
