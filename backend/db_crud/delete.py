from mock_database import mock_database

def db_delete(table, args):
    primary_key = next(iter(args))
    entry = None

    for log in mock_database[table]:
        if log.get(primary_key) == args.get(primary_key):
            entry = log
            break
        
    if entry:
        mock_database[table].remove(entry)
        return {'message': f'success | deleted from {table}'}, 200
    else:
        return {'message': f'failure | could not delete from {table}'}, 404