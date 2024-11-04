def check_application_status(application_id):
    """Check the status of an adoption application.

    Args:
        application_id (int): The ID of the application to check.

    Returns:
        dict: A dictionary containing the application status, or an error message if not found.
    """
    application = next(
    (app for app in mock_database['applications'] if app['application_id'] == application_id),
    None
)
    if application:
        return {'application_id': application_id, 'status': application['status']}
    return {'error': 'Application not found'}

def login_user(username, password):
    """Authenticate a user based on username and password.

    Args:
        username (str): The username of the user.
        password (str): The password of the user.

    Returns:
        dict: A dictionary containing the authentication result. On success, includes user data.
    """
    user = next((u for u in mock_database['users'] if u['username'] == username), None)
    if user and user['password'] == password:
        return {'status': 'success', 'user_data': user['data']}
    return {'status': 'fail', 'message': 'Invalid credentials'}