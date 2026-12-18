# Get the github username from the request
    username = request.args.get('username')
    
    if not username:
        return jsonify({'error': 'Username is required'}), 400
    
    # Make a request to the GitHub API
    response = requests.get(f'https://api.github.com/users/{username}')
    
    # Check if the request was successful
    if response.status_code == 200:
        # Return the github info of the user
        return response.json()
    else:
        # Return an error message
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
