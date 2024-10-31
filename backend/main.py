"""Centralized location for app routes"""

from flask import Flask, jsonify, request
from flasgger import Swagger

#admin helper function imports
from db_crud.crud_main import crud_main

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

if __name__ == "__main__":
    app.run(debug=True)
