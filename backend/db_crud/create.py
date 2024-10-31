"""CREATE operation on database"""

from mock_database import mock_database

def db_create(table, args):
    """Creates a new entry in database

    Args:
        table (string): table in database to create new entry
        args (dict): dict of key pair values to create new entry

    Returns:
        dict: contains message related status
        int: status code
    """
    new_entry = {}

    primary_key = next(iter(mock_database[table][0]))
    last_entry = mock_database[table][-1]

    new_entry[primary_key] = last_entry[primary_key] + 1

    for key, value in args.items():
        new_entry[key] = value

    mock_database[table].append(new_entry)
    return {'message': f'success | new entry in {table}'}, 201

def save_mock_application(application_id, status, questionnaire):
    """Save new application data in the mock database.

    Args:
        application_id (int): The ID for the new application.
        status (str): The status of the application.
        questionnaire (dict): The questionnaire data submitted by the user.

    Returns:
        None
    """
    new_application = {
        "application_id": application_id,
        "user_id": len(mock_database["applications"]) + 1,
        "questionnaire": questionnaire,
        "status": status,
        "last_updated": "2024-10-30 10:00:00" 
    }
    mock_database['applications'].append(new_application)
    