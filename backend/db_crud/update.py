from mock_database import mock_database

def db_update(table, args):
    primary_key  = next(iter(args))
    entry = None

    for log in mock_database[table]:
        if log.get(primary_key) == args.get(primary_key):
            entry = log
            break
    
    if entry:
        for key, value in args.items():
            if key != primary_key:
                entry[key] = value
        return {'message': f'success | updated entry from {table}'}, 200
    else:
        return {'message': f'failure | could not update entry from {table}'}, 400
        