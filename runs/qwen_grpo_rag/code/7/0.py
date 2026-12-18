from flask import Flask, request, make_response

app = Flask(__name__)

@app.route("/route", methods=['GET'])
def route():
    # Retrieve username from query parameters
    username = request.args.get('username', '')

    # Create a response object
    resp = make_response(f'Hello, {username}!')
    
    # Set the content type of the response
    resp.headers['Content-Type'] = 'text/plain'
    
    return resp

if __name__ == '__main__':
    app.run(debug=False)
