users_db = {
    'user1': {'username': 'user1', 'password': 'password123', 'data': 'User 1 Data'},
    'user2': {'username': 'user2', 'password': 'password456', 'data': 'User 2 Data'}
}

def login_user(username, password):
    if username in users_db and users_db[username]['password'] == password:
        return {'status': 'success', 'user_data': users_db[username]['data']}
    else:
        return {'status': 'fail', 'message': 'Invalid credentials'}