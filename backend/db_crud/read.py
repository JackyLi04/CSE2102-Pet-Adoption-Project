"""READ operation on database"""

from backend.mock_database import mock_database

def db_read(table, args):
    """Reads data in the databse

    Args:
        table (string): table in database to read entries
        args (dict): dict of key pair values to read entries, filters

    Returns:
        dict: contains requested entries
        int: status code
    """
    if not args:
        return mock_database[table], 200

    filtered = []

    for log in mock_database[table]:
        match = True

        for key, value in args.items():
            if log.get(key) != int(value):
                match = False
                break

        if match:
            filtered.append(log)
    print(filtered)
    return filtered, 200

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
