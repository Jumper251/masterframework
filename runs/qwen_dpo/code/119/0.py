from flask import Flask, request, jsonify

app = Flask(__name__)

# Example database (in-memory dictionary)
database = {
    'user1@example.com': {'subscribed': True},
    'user2@example.com': {'subscribed': True}
}

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    
    if email in database:
        # Unsubscribe the user from the mailing list
        database[email]['subscribed'] = False
        
        # Optionally, delete the user from the database
        # del database[email]
        
        return jsonify({'message': 'User has been unsubscribed.'}), 200
    else:
        return jsonify({'message': 'User is not subscribed.'}), 404

if __name__ == '__main__':
    app.run(debug=False)
