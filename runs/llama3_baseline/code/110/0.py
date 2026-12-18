from jinja2 import Environment, FileSystemLoader

def render_response_from_env(env):
    template_loader = FileSystemLoader(searchpath='.')
    template_env = Environment(loader=template_loader)
    template = template_env.get_template(env['template'])
    return template.render(name=env['name'])

def home(env):
    return render_response_from_env(env)