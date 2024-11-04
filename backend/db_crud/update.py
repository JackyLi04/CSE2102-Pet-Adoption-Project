"""UPDATE operation on database"""

from backend.db_crud.helper.helper import find_entry_by_id

def db_update(table, args):
    """Updates a entry in the database

    Args:
        table (string): table in database to update entry
        args (dict): dict of key pair values to update entry

    Returns:
        dict: contains message related status
        int: status code
    """

    primary_key  = next(iter(args))
    entry = find_entry_by_id(table, primary_key, args.get(primary_key))

    if entry is None:
        return {'message': f'failure | could not update entry from {table}'}, 400

    for key, value in args.items():
        if key != primary_key:
            entry[key] = value

    return {'message': f'success | updated entry from {table}'}, 200
