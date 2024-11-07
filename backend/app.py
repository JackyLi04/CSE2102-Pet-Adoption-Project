"""Centralized location for app routes"""

from flask import Flask, jsonify, request
from flasgger import Swagger

from db_crud.crud_main import crud_main
from db_crud.create import db_create
from db_crud.delete import db_delete
from db_crud.update import db_update
from db_crud.read import db_read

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

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
