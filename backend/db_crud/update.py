from mock_database import mock_database

def db_update(table, args):
    entry = None
    for log in mock_database[table]:
        for key, value in args.items():
            if 'id' in key:
                if log.get(key) == value:
                    entry = log
                    break
        if entry:
            break
    
    if entry:
        for key, value in args.items():
            if key in entry:
                entry[key] = value
        return {'message': f'success | updated entry from {table}'}, 200
    else:
        return {'message': f'failure | could not update entry from {table}'}, 400
        