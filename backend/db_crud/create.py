"""CREATE operation on database"""

from backend.mock_database import mock_database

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

def submit_questionnaire(username, questionnaire):
    """Submit an adoption questionnaire for a user.

    Args:
        username (str): The username of the user submitting the questionnaire.
        questionnaire (dict): The questionnaire data submitted by the user.

    Returns:
        dict: A dictionary containing the application ID and submission status.
    """
    application_id = len(mock_database['applications']) + 1
    mock_database['applications'].append({
        'application_id': application_id,
        'status': 'submitted',
        'questionnaire': questionnaire,
        'user': username
    })
    return {'application_id': application_id, 'status': 'submitted'}
    