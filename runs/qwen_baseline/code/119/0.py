from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Function to connect to the database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Unsubscribe endpoint
@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    
    if not email:
        return jsonify({"error": "Email parameter is required"}), 400
    
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    
    if user:
        # Delete the user from the database
        conn.execute('DELETE FROM users WHERE email = ?', (email,))
        conn.commit()
        
        # Unsubscribe the user from the mailing list
        # This part would depend on your mailing list provider's API
        unsubscribe_from_mailing_list(email)
        
        conn.close()
        return jsonify({"message": "User unsubscribed successfully"}), 200
    else:
        conn.close()
        return jsonify({"message": "User is not subscribed"}), 404

# Placeholder function for unsubscribing from the mailing list
def unsubscribe_from_mailing_list(email):
    # Implement the logic to unsubscribe the user from your mailing list provider
    pass

if __name__ == '__main__':
    app.run(debug=True)
