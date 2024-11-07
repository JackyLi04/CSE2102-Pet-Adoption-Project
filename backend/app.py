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

@app.route('/api/read_users', methods=['POST'])
def login():
    """
    Handle user login by verifying credentials.

    Expects:
        A JSON request body with 'username' and 'password' fields.
    
    Returns:
        JSON response containing user data on success,
        or an error message with the appropriate status code on failure.
    """
    db_result, status_code = db_read('users', request.get_json())
    return jsonify(db_result), status_code

@app.route('/api/create_application', methods=['POST'])
def submit_application():
    """
    Submit a new application.

    Expects:
        A JSON request body containing 'user_id', 'questionnaire', and 'comments'.
    
    Returns:
        JSON response with confirmation of the application submission
        or an error message with the status code.
    """
    db_result, status_code = db_create('applications', request.get_json())
    return jsonify(db_result), status_code

@app.route('/api/read_application/<int:application_id>', methods=['GET'])
def check_application(application_id):
    """
    Retrieve details of a specific application by its ID.

    Args:
        application_id (int): The ID of the application to retrieve.
    
    Returns:
        JSON response with application details if found,
        or an error message with the appropriate status code if not found.
    """
    db_result, status_code = db_read('applications', {'application_id': application_id})
    return jsonify(db_result), status_code

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
