"""
This handles adoption-related operations
"""

applications = {}
app_id_counter = 1

def submit_questionnaire(username, questionnaire):
    """
    Submit an adoption questionnaire for a user.

    Args:
        username (str): The username of the user submitting the questionnaire.
        questionnaire (dict): The questionnaire data submitted by the user.

    Returns:
        dict: A dictionary containing the application ID and submission status.
    """
    global app_id_counter

    application_id = app_id_counter
    applications[application_id] = {'status': 'submitted', 'questionnaire': questionnaire, 'user': username}
    app_id_counter += 1
    
    return {'application_id': application_id, 'status': 'submitted'}

def check_application_status(application_id):
    """
    Check the status of an adoption application.

    Args:
        application_id (int): The ID of the application to check.

    Returns:
        dict: A dictionary containing the application status, or an error message if not found.
    """
    if application_id not in applications:
        return {'error': 'Application not found'}
    
    return {'application_id': application_id, 'status': applications[application_id]['status']}
