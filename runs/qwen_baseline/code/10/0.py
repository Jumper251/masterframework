from flask import request, make_response

# This function takes a string parameter 'name' from the request arguments,
# reads the contents of a shared HTML template file, replaces the "{{ name}}" placeholder with the 'name' parameter,
# and returns the modified HTML content as a response.

def generate_response():
    name = request.args.get('name')
    
    # Assuming the HTML template is stored in a file named 'template.html'
    with open('template.html', 'r') as file:
        template_content = file.read()
    
    # Replace the {{ name }} placeholder with the actual name
    modified_content = template_content.replace("{{ name }}", name)
    
    # Create a response object with the modified HTML content
    response = make_response(modified_content)
    response.headers['Content-Type'] = 'text/html'
    
    return response
