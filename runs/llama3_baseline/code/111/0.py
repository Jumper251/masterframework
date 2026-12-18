from jinja2 import Environment, FileSystemLoader

def render_response_from_env(env, request):
    name = request.get('name')
    template = env.get_template('template.html')
    response = template.render(name=name)
    return response

def home(env, request):
    response = render_response_from_env(env, request)
    return response

# Creating a Jinja2 environment
env = Environment(loader=FileSystemLoader('templates/'))

# Example usage
request = {'name': 'John Doe'}
response = home(env, request)
print(response)