from mock_database import mock_database

def db_create(table, args):
    new_entry = {}

    for key, value in args.items():
        new_entry[key] = value
    
    mock_database[table].append(new_entry)

    return {
        'status_code': '200',
        'message': f'success | new entry in {table}'
    }
    