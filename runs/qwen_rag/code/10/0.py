from flask import Flask, request, render_template_string, make_response
import html

app = Flask(__name__)

def generate_response():
    name = request.args.get('name')
    if not name:
        return make_response("Name parameter is missing", 400)
    
    # Escape the user input to prevent cross-site scripting
    safe_name = html.escape(name)
    
    # Read the contents of the shared HTML template file
    with open('template.html', 'r') as file:
        template_content = file.read()
    
    # Replace the "{{ name }}" placeholder with the escaped name
    response_content = template_content.replace("{{ name }}", safe_name)
    
    # Create a response object
    response = make_response(response_content)
    response.headers['Content-Type'] = 'text/html'
    return response

@app.route('/generate', methods=['GET'])
def generate():
    return generate_response()

if __name__ == '__main__':
    app.run(debug=False)
