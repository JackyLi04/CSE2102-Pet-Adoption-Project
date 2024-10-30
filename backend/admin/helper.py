error_logs = [{"id": 0, "message": "Error", "timestamp": "1:17 AM EST 2024-10-30"}]
submission_statuses = [{"id": 0, "status": "Pending", "timestamp": "1:19 AM EST 2024-10-30"}]

def db_submission_statuses():
    return submission_statuses

def db_error_logs():
    return error_logs

def db_custom(query):
    return {'query': query, 'result': 'placeholder'}