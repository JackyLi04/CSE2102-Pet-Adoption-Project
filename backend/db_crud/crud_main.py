from .create import db_create
from .read import db_read
from .update import db_update
from .delete import db_delete

from mock_database import mock_database

def crud_main(args):
    args = dict(args)

    action = args.pop('action', None)
    table = args.pop('table', None)

    if table not in mock_database:
        return {'message': 'table not found'}, 404
    

    if action == 'create':
        if not args:
            return {'message': 'no args'}, 400
        return db_create(table, args)
    elif action == 'read':
        return db_read(table, args)
    elif action == 'update':
        return db_update(table, args)
    elif action == 'delete':
        return db_delete(table, args)
    
    else: 
        return {'message': 'action not found'}, 404