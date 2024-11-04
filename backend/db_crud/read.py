"""READ operation on database"""

from backend.mock_database import mock_database

def db_read(table, args):
    """Reads data in the databse

    Args:
        table (string): table in database to read entries
        args (dict): dict of key pair values to read entries, filters

    Returns:
        dict: contains requested entries
        int: status code
    """
    if not args:
        return mock_database[table], 200

    filtered = []

    for log in mock_database[table]:
        match = True

        for key, value in args.items():
            if log.get(key) != int(value):
                match = False
                break

        if match:
            filtered.append(log)
    print(filtered)
    return filtered, 200

