from flask import Flask, request, render_template_string
import html

app = Flask(__name__)

def render_response_from_env(env, request):
    # Get the user input from the form
    user_name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    # Get the template from the environment
    template = env.get_template('template.html')
    # Render the template with the name parameter from the request
    rendered_template = template.render(user_name=safe_user_name)
    # Return a response with the rendered template
    return rendered_template

@app.route('/home', methods=['GET'])
def home():
    # Get the environment
    env = Environment(loader=FileSystemLoader('templates'), autoescape=True)
    # Call the render_response_from_env function with the env variable
    response = render_response_from_env(env, request)
    # Return the response from the render_response_from_env
    return response

if __name__ == '__main__':
    app.run(debug=False)
