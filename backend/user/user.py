from flask import Blueprint, request, jsonify # type: ignore

# Define a blueprint for user-related routes
user_routes = Blueprint('user', __name__)

# Mock user database for demo purposes
users_db = {
    'user1': {'username': 'user1', 'password': 'password123', 'data': 'User 1 Data'},
    'user2': {'username': 'user2', 'password': 'password456', 'data': 'User 2 Data'}
}

# Route to handle login
@user_routes.route('/login', methods=['POST'])
def login():
    credentials = request.json
    username = credentials.get('username')
    password = credentials.get('password')

    if username in users_db and users_db[username]['password'] == password:
        # Return success or fail response and user data
        return jsonify({'status': 'success', 'user_data': users_db[username]['data']}), 200
    else:
        return jsonify({'status': 'fail', 'message': 'Invalid credentials'}), 401
