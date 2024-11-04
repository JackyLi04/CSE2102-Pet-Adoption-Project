"""Caller function for CRUD operations"""

from backend.db_crud.create import db_create
from backend.db_crud.read import db_read
from backend.db_crud.update import db_update
from backend.db_crud.delete import db_delete

from backend.mock_database import mock_database

def crud_main(args):
    """Routes call upon this helper function

    Extracts action and table from args to decide which operation
    to perform and upon which table in the database

    Also does checks to ensure table exists in database and enough
    args are present for CUD

    Args:
        args (dict): key pair values containg parameters for operations

    Returns:
        dict: A message related to the status (CUD) or the requested logs (R).
        int: The status code of the request.
    """
    args = dict(args)

    action = args.pop('action', None)
    table = args.pop('table', None)

    result = None

    if table not in mock_database:
        return {'message': 'table not found'}, 404
    if not args and action != 'read':
        return {'message': 'no args'}, 400

    if action == 'create':
        result = db_create(table, args)
    if action == 'read':
        result = db_read(table, args)
    if action == 'update':
        result = db_update(table, args)
    if action == 'delete':
        result = db_delete(table, args)

    if result is None:
        return {'message': 'action not found'}, 404

    return result
