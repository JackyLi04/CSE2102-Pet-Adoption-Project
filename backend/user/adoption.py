from flask import Blueprint, request, jsonify # type: ignore

# Defines a blueprint for adoption-related routes
adoption_routes = Blueprint('adoption', __name__)

# Mock database for storing applications
applications = {}  # Simulates a database of applications
app_id_counter = 1  # Mock ID generator for applications

# Route for questionnaire submission
@adoption_routes.route('/submit_questionnaire', methods=['POST'])
def submit_questionnaire():
    global app_id_counter
    questionnaire_data = request.json.get('questionnaire')

    if not questionnaire_data:
        return jsonify({'error': 'No questionnaire data provided'}), 400
    if not validate_questionnaire(questionnaire_data):
        return jsonify({'error': 'Invalid questionnaire data'}), 400

    # Stores the application in the mock database
    application_id = app_id_counter
    applications[application_id] = {'status': 'submitted', 'questionnaire': questionnaire_data}
    app_id_counter += 1

    return jsonify({'application_id': application_id, 'status': 'submitted'}), 200

# Route for application status
@adoption_routes.route('/check_status/<int:application_id>', methods=['GET'])
def check_status(application_id):
    if application_id not in applications:
        return jsonify({'error': 'Application not found'}), 404

    status = applications[application_id]['status']
    return jsonify({'application_id': application_id, 'status': status}), 200

def validate_questionnaire(questionnaire):
    # Example of validation logic 
    if 'answers' in questionnaire and isinstance(questionnaire['answers'], list):
        return True
    return False
