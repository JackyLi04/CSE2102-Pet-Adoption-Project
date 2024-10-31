from mock_database import mock_database

def db_read(table, args):
    if not args:
        return mock_database[table], 200
    
    filtered = []

    for log in mock_database[table]:
        match = True

        for key, value in args.items():
            if log.get(key) != value:
                match = False
                break
        
        if match:
            filtered.append(log)

    return filtered, 200
