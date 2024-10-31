"""Centralized location for app routes"""

from flask import Flask, jsonify, request
from flasgger import Swagger

#admin helper function imports
from db_crud.crud_main import crud_main
#user helper function imports
from user.user_routes import login_user
from pet.adoption_routes import submit_questionnaire, check_application_status

app = Flask(__name__)
Swagger(app)

# admin routes
@app.route('/api/admin/logs', methods=['GET'])
def get_error_logs():
    """Calls upon CRUD to read from database, requires
    query parameters action and table for functionality

    Other args specify filters on the table but are not requried

    Returns:
        dict: Error logs requested
        int: status code of the request
    """
    error_logs, status_code = crud_main(request.args)
    return jsonify(error_logs), status_code

@app.route('/api/admin/statuses', methods=['GET'])
def get_submission_statuses():
    """Calls upon CRUD to read from database, requires
    query parameters action and table for functionality

    Other args specify filters on the table but are not requried

    Returns:
        dict: Error logs requested
        int: status code of the request
    """
    submission_statuses, status_code = crud_main(request.args)
    return jsonify(submission_statuses), status_code

@app.route('/api/admin/db_query', methods=['GET', 'POST'])
def post_db_query():
    """Calls upon crud_main to perform CRUD operations on the database, 
    requires query parameters `action` and `table` for functionality.

    Can either be from request.args of GET or request.json of POST.

    Besides the READ operation, must have additional parameters besides the 
    required ones mentioned above.

    Returns:
        dict: A message related to the status (CUD) or the requested logs (R).
        int: The status code of the request.
    """

    db_result, status_code = crud_main(request.json)
    return jsonify(db_result), status_code

# ---ADMIN ALEX--- #
@app.route('/api/admin/application_forms', methods=['GET'])
def get_application_forms():
    '''function to get application forms from db with crud'''
    forms, status_code = crud_main(request.args)
    return jsonify(forms), status_code

@app.route('/api/admin/application_forms/<int:application_id>', methods=['GET', 'DELETE'])
def get_form_id(application_id):
    '''get form id from db with crud'''
    id, status_code = crud_main(request.args)
    return jsonify(id), status_code

def del_form():
    '''delete form by id from crud'''
    db_result, status_code = crud_main(request.json)
    return jsonify(db_result), status_code

@app.route('/api/admin/application_forms/<int:application_id>/status', methods=['GET'])
def get_form_status(application_id):
    '''get form status by id'''
    status, status_code = crud_main(request.args)
    return jsonify(status), status_code

# user routes
@app.route('/api/login', methods=['POST'])
def login():
    """
    Handle user login by verifying credentials.

    Expects a JSON request body with 'username' and 'password' fields.
    Calls the login_user function from user_routes.py for authentication.

    Returns:
        JSON response containing user data on success, or an error message on failure.
    """
    credentials = request.json
    username = credentials.get('username')
    password = credentials.get('password')

    # Call login function from user_routes.py
    result = login_user(username, password)
    if result['status'] == 'success':
        return jsonify(result), 200
    else:
        return jsonify(result), 401

@app.route('/api/submit_questionnaire', methods=['POST'])
def submit_questionnaire_route():
    """
    Submit an adoption questionnaire.

    Expects a JSON request body with 'username' and 'questionnaire' fields.
    Calls submit_questionnaire from adoption_routes.py.

    Returns:
        JSON response containing the application ID and status, or an error message if missing data.
    """
    data = request.json
    username = data.get('username')
    questionnaire = data.get('questionnaire')
    if not username or not questionnaire:
        return jsonify({'error': 'Missing username or questionnaire'}), 400

    # Call submit_questionnaire function from adoption_routes.py
    result = submit_questionnaire(username, questionnaire)
    return jsonify(result), 200

@app.route('/api/check_status/<int:application_id>', methods=['GET'])
def check_status(application_id):
    """
    Check the status of an adoption application.

    URL parameter:
        application_id (int): The ID of the application to check.

    Returns:
        JSON response containing the application status, or an error message if not found.
    """
    # Call check_application_status function from adoption_routes.py
    result = check_application_status(application_id)
    if 'error' in result:
        return jsonify(result), 404
    return jsonify(result), 200

# user routes
@app.route('/api/login', methods=['POST'])
def login():
    """
    Handle user login by verifying credentials.

    Expects a JSON request body with 'username' and 'password' fields.
    Calls the login_user function from user_routes.py for authentication.

    Returns:
        JSON response containing user data on success, or an error message on failure.
    """
    credentials = request.json
    username = credentials.get('username')
    password = credentials.get('password')

    # Call login function from user_routes.py
    result = login_user(username, password)
    if result['status'] == 'success':
        return jsonify(result), 200
    else:
        return jsonify(result), 401

@app.route('/api/submit_questionnaire', methods=['POST'])
def submit_questionnaire_route():
    """
    Submit an adoption questionnaire.

    Expects a JSON request body with 'username' and 'questionnaire' fields.
    Calls submit_questionnaire from adoption_routes.py.

    Returns:
        JSON response containing the application ID and status, or an error message if missing data.
    """
    data = request.json
    username = data.get('username')
    questionnaire = data.get('questionnaire')
    if not username or not questionnaire:
        return jsonify({'error': 'Missing username or questionnaire'}), 400

    # Call submit_questionnaire function from adoption_routes.py
    result = submit_questionnaire(username, questionnaire)
    return jsonify(result), 200

@app.route('/api/check_status/<int:application_id>', methods=['GET'])
def check_status(application_id):
    """
    Check the status of an adoption application.

    URL parameter:
        application_id (int): The ID of the application to check.

    Returns:
        JSON response containing the application status, or an error message if not found.
    """
    # Call check_application_status function from adoption_routes.py
    result = check_application_status(application_id)
    if 'error' in result:
        return jsonify(result), 404
    return jsonify(result), 200

if __name__ == "__main__":
    app.run(debug=True)