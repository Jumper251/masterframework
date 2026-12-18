from flask import Flask, request, jsonify

app = Flask(__name__)

# Mock database of subscribers
subscribers = ["example@example.com", "test@test.com"]

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    
    if email in subscribers:
        subscribers.remove(email)
        return jsonify({'message': 'User unsubscribed successfully'}), 200
    else:
        return jsonify({'message': 'User not subscribed'}), 404

if __name__ == '__main__':
    app.run(debug=False)
