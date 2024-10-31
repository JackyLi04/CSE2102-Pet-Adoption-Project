from mock_database import mock_database

def db_delete(table, args):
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
        mock_database[table].remove(entry)
        return {'message': f'success | deleted from {table}'}, 200
    else:
        return {'message': f'failure | could not delete from {table}'}, 404