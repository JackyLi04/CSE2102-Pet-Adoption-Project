from flask import Flask, jsonify, request

#admin helper function imports
from admin.helper import db_submission_statuses, db_error_logs, db_custom
#user helper function imports
from user.user_routes import login_user
from pet.adoption_routes import submit_questionnaire, check_application_status


# admin routes
@app.route('api/admin/logs', methods=['GET'])
def get_error_logs():
    error_logs = db_error_logs
    return jsonify(error_logs), 200

@app.route('api/admin/statuses', methods=['GET'])
def get_submission_statuses():
    submission_statuses = db_submission_statuses()
    return jsonify(submission_statuses), 200

@app.route('api/admin/db_query', methods=['POST'])
def post_db_query():
    query = request.json.get('query')
    if not query:
        return jsonify({'error': 'query parameter is required'}), 400
    
    db_result = db_custom(query)
    return jsonify(db_result), 200

# user routes
@app.route('/api/login', methods=['POST'])
def login():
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
    
    # Call check_application_status function from adoption_routes.py
    result = check_application_status(application_id)
    if 'error' in result:
        return jsonify(result), 404
    return jsonify(result), 200
