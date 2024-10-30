applications = {}
app_id_counter = 1

def submit_questionnaire(username, questionnaire):
    global app_id_counter

    application_id = app_id_counter
    applications[application_id] = {'status': 'submitted', 'questionnaire': questionnaire, 'user': username}
    app_id_counter += 1
    
    return {'application_id': application_id, 'status': 'submitted'}

def check_application_status(application_id):
    if application_id not in applications:
        return {'error': 'Application not found'}
    
    return {'application_id': application_id, 'status': applications[application_id]['status']}
