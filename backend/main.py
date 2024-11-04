"""Centralized location for app routes"""

from flask import Flask, jsonify, request
from flasgger import Swagger

#import CRUD functions
from backend.db_crud.crud_main import crud_main
from backend.db_crud.create import db_create
from backend.db_crud.read import db_read, login_user, check_application_status

#user helper function imports
from backend_depreciated.helper_pets import filter_pets_helper, get_pet_details_helper
from backend_depreciated.helper_visit import schedule_visit_helper

app = Flask(__name__)
Swagger(app)

@app.route('/api/db_query', methods=['GET', 'POST'])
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
