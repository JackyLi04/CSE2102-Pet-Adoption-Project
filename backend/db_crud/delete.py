"""DELETE operation on database"""

from backend.db_crud.helper.helper import find_entry_by_id
from backend.mock_database import mock_database

def db_delete(table, args):
    """Deletes a entry in the database

    Args:
        table (string): table in database to delete entry
        args (dict): dict of key pair values to delete entry

    Returns:
        dict: contains message related status
        int: status code
    """

    primary_key = next(iter(args))
    entry = None

    entry = find_entry_by_id(table, primary_key, args.get(primary_key))

    if entry is None:
        return {'message': f'failure | could not delete from {table}'}, 404

    mock_database[table].remove(entry)
    return {'message': f'success | deleted from {table}'}, 200
