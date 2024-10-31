from mock_database import mock_database

def db_create(table, args):
    new_entry = {}

    primary_key = next(iter(mock_database[table][0]))
    last_entry = mock_database[table][-1]
    
    new_entry[primary_key] = last_entry[primary_key] + 1

    for key, value in args.items():
        new_entry[key] = value
    
    mock_database[table].append(new_entry)
    print(mock_database)
    return {'message': f'success | new entry in {table}'}, 201
    