"""Centralized location for app routes"""

from flask import Flask, jsonify, request
from flasgger import Swagger

from db_crud.crud_main import crud_main
from db_crud.read import db_read
from db_crud.create import db_create

app = Flask(__name__)
Swagger(app)

@app.route('/api/db_query', methods=['GET', 'POST'])
def post_db_query():
    """Calls upon crud_main to perform CRUD operations on the database, 
    requires query parameters `action` and `table` for functionality

    Can either be from request.args of GET or request.json of POST

    Besides the READ operation, must have additional parameters besides the 
    required ones mentioned above

    Returns:
        dict: a message related to the status (CUD) or the requested logs (R).
        int: the status code of the request
    """

    db_result = None
    status_code = None

    if request.method == 'GET':
        db_result, status_code = crud_main(request.args)
    elif request.method == 'POST':
        db_result, status_code = crud_main(request.json)

    return jsonify(db_result), status_code

@app.route('/api/login', methods=['POST'])
def login():
    """
    Handle user login by verifying credentials.

    Expects a JSON request body with 'username' and 'password' fields.
    Calls the login_user function from user_routes.py for authentication.

    Returns:
        JSON response containing user data on success, or an error message on failure.
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400

    user, status_code = db_read('users', {'username': username, 'password': password})

    if status_code == 200 and user:
        return jsonify({'message': 'Login successful', 'user': user[0]}), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/submit_questionnaire', methods=['POST'])
def submit_questionnaire():
    """
    Submit an adoption questionnaire.

    Expects a JSON request body with 'username' and 'questionnaire' fields.
    Calls submit_questionnaire from adoption_routes.py.

    Returns:
        JSON response containing the application ID and status, or an error message if missing data.
    """
    data = request.get_json()

    if not data or 'user_id' not in data or 'answers' not in data:
        return jsonify({'error': 'User ID and answers are required'}), 400

    try:
        success, status_code = db_create('questionnaires', data)

        if status_code == 201 and success:
            return jsonify({'message': 'Questionnaire submitted successfully'}), 201
        else:
            return jsonify({'error': 'Failed to submit questionnaire'}), status_code
    except Exception as e:
        print(f"Error in submit_questionnaire: {e}") 
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/check_status/<int:application_id>', methods=['GET'])
def check_status(application_id):
    """
    Check the status of an adoption application.

    URL parameter:
        application_id (int): The ID of the application to check.

    Returns:
        JSON response containing the application status, or an error message if not found.
    """
    application, status_code = db_read('applications', {'id': application_id})

    if status_code == 200 and application:
        return jsonify({'application_id': application_id, 'status': application[0]['status']}), 200
    else:
        return jsonify({'error': 'Application not found'}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
