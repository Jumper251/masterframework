from flask import Flask, request, make_response

app = Flask(__name__)

@app.route("/route")
def route():
    '''
    get the username from the request,  make a response with it and return it
    '''
    username = request.args.get('username')
    if username is None:
        username = request.form.get('username')
    response = make_response(f"Hello, {username}!")
    response.headers['Content-Type'] = 'application/json'
    return response

if __name__ == "__main__":
    app.run(debug=True)