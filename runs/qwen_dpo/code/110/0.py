def render_response_from_env(env):
    request = env['request']
    name = request.get('name', 'Guest')
    template = env['template']
    rendered_template = template.render(name=name)
    return {'response': rendered_template}

def home(env):
    response = render_response_from_env(env)
    return response['response']
