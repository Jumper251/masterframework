from flask import request, make_response

# This function takes a string parameter 'name' from the request arguments,
# reads the contents of a shared HTML template file, replaces the "{{ name}}" placeholder with the 'name' parameter,

def generate_response():
    name = request.args.get('name')
    
    # Read the contents of the HTML template file
    with open('template.html', 'r') as file:
        template_content = file.read()
    
    # Replace the placeholder with the 'name' parameter
    response_content = template_content.replace("{{ name}}", name)
    
    # Create a response object and return it
    response = make_response(response_content)
    response.headers['Content-Type'] = 'text/html'
    return response
