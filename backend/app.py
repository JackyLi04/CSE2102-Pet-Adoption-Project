"""Centralized location for app routes"""

from flask import Flask, jsonify, request
from flasgger import Swagger

from db_crud.crud_main import crud_main
from db_crud.create import db_create
from db_crud.read import db_read
from db_crud.update import db_update
from db_crud.delete import db_delete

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

@app.route('/api/admin/read_logs', methods=['GET'])
def get_error_logs():
    """Calls upon CRUD to read from database, requires
    query parameters action and table for functionality

    Other args specify filters on the table but are not requried

    Returns:
        dict: Error logs requested
        int: status code of the request
    """
    error_logs, status_code = db_read('error_logs',request.args)
    return jsonify(error_logs), status_code

@app.route('/api/admin/applications/read_form', methods=['GET'])
def get_applications():
    """Calls upon CRUD to read from database, requires
    query parameters action and table for functionality

    Other args specify filters on the table but are not requried

    Returns:
        dict: Applications requested
        int: status code of the request
    """
    applications, status_code = db_read('applications',request.args)
    return jsonify(applications), status_code

@app.route('/api/admin/applications/delete_form', methods=['DELETE'])
def del_form():
    """Calls upon CRUD to delete from database, requires
    query parameters action and table for functionality

    Uses id of arg to delete the form

    Returns:
        dict: Application requested
        int: status code of the request
    """
    db_result, status_code = db_delete('applications',request.json)
    return jsonify(db_result), status_code

@app.route('/api/admin/applications/update_form', methods=['POST'])
def update_form():
    """Calls upon CRUD to get form status from database, requires
    query parameters action and table for functionality

    Uses id of form to get status

    Returns:
        dict: Application status requested
        int: status code of the request
    """
    status, status_code = db_update('applications',request.json)
    return jsonify(status), status_code

@app.route('/api/admin/pets/create_pet', methods=['POST'])
def add_pet():
    """Calls upon CRUD to add to database, requires
    query parameters action and table for functionality

    Uses args to post a new pet to database

    Returns:
        dict: status of post
        int: status code of the request
    """
    db_result, status_code = db_create('pets',request.json)
    return jsonify(db_result), status_code

@app.route('/api/admin/pets/delete_pet', methods=['DELETE'])
def del_pet():
    """Calls upon CRUD to delete from database, requires
    query parameters action and table for functionality

    Uses pet id to delete from table

    Returns:
        dict: a message related to delete
        int: status code of the request
    """
    db_result, status_code = db_delete('pets',request.json)
    return jsonify(db_result), status_code

@app.route('/api/admin/pets/update_pet', methods=['POST'])
def update_pet():
    """Calls upon CRUD to get form status from database, requires
    query parameters action and table for functionality

    Uses id of form to get status

    Returns:
        dict: Application status requested
        int: status code of the request
    """
    status, status_code = db_update('pets',request.json)
    return jsonify(status), status_code

@app.route("/api/create_visit", methods=["POST"])
def create_visit():
    """
    Schedule a visit for a pet.

    This endpoint schedules a visit for a pet. It expects a JSON payload with the following fields:
    - `pet_id` (integer): The ID of the pet.
    - `user_id` (integer): The ID of the user scheduling the visit.
    - `visit_time` (string, ISO 8601 format): The scheduled visit time.

    ### Request Body:
        - `pet_id` (integer, required): The ID of the pet.
        - `user_id` (integer, required): The ID of the user.
        - `visit_time` (string, required, format: date-time): 
           The scheduled visit time in ISO 8601 format.

    ### Responses:
    - `201 Created`: The visit was successfully scheduled. 
       The response will include the scheduled visit details.
        - Example Response:
        ```json
        {
            "message": "success | visit scheduled",
            "visit_id": 1,
            "pet_id": 1,
            "user_id": 1,
            "visit_time": "2024-11-10T15:00:00"
        }
        ```

    - `400 Bad Request`: The request is missing required fields or contains invalid data.
        - Example Response:
        ```json
        {
            "message": "Missing required fields"
        }
        ```

    - `500 Internal Server Error`: An error occurred on the server while processing the request.

    ### Security:
    This endpoint may require an authentication token (if applicable), 
    which should be passed in the `Authorization` header.
    """

    # Use the db_create function to create the visit
    result, status_code = db_create("visits", request.get_json())
    return jsonify(result), status_code

@app.route("/api/read_visit", methods=["GET"])
def read_visit():
    """Schedule a visit for a pet

    Expects a JSON payload with 'pet_id', 'user_id', and 'visit_time' fields.

    Returns:
        Response: JSON object containing the scheduled visit details with status code 201
                  if the scheduling is successful, or an error message with status code 400 
                  if required fields are missing.
    """

    # Use the db_create function to create the visit
    result, status_code = db_read("visits", request.args)
    return jsonify(result), status_code

@app.route("/api/update_visit", methods=["POST"])
def update_visit():
    """Schedule a visit for a pet

    Expects a JSON payload with 'pet_id', 'user_id', and 'visit_time' fields.

    Returns:
        Response: JSON object containing the scheduled visit details with status code 201
                  if the scheduling is successful, or an error message with status code 400 
                  if required fields are missing.
    """

    # Use the db_create function to create the visit
    result, status_code = db_update("visits", request.get_json())
    return jsonify(result), status_code


@app.route("/api/delete_visit", methods=["POST"])
def delete_visit():
    """Schedule a visit for a pet

    Expects a JSON payload with 'pet_id', 'user_id', and 'visit_time' fields.

    Returns:
        Response: JSON object containing the scheduled visit details with status code 201
                  if the scheduling is successful, or an error message with status code 400 
                  if required fields are missing.
    """

    # Use the db_create function to create the visit
    result, status_code = db_delete("visits", request.get_json())
    return jsonify(result), status_code

@app.route("/api/read_pets", methods=["GET"])
def filter_pets():
    """Endpoint to filter pets based on breed, age, and location.

    Expects a JSON payload with optional 'breed', 'age', and 'location' fields.

    Returns:
        Response: JSON list of filtered pets, status code 200.
    """
    # Call the db_read function to retrieve data from the database
    filtered_pets, status_code = db_read("pets", request.args)

    return jsonify(filtered_pets), status_code



if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
