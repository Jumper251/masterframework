from flask import Flask, request, render_template_string

app = Flask(__name__)

def render_response_from_env(env):
    # Get the 'name' parameter from the request
    name = request.args.get('name', default='Guest')
    
    # Get the template from the environment
    template = env.get_template('template.html')
    
    # Render the template with the 'name' parameter
    rendered_template = template.render(name=name)
    
    # Return a response with the rendered template
    return rendered_template

@app.route('/home', methods=['GET'])
def home():
    # Call the render_response_from_env function with the 'env' variable
    response = render_response_from_env(app.jinja_env)
    
    # Return the response from the render_response_from_env
    return response

if __name__ == '__main__':
    app.run(debug=False)
