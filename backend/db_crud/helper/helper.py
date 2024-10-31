"""Contains helper functions related to CRUD operations"""

from backend.mock_database import mock_database

def find_entry_by_id(table, primary_key, value):
    """Find an entry in the specified table by primary key value.

    Args:
        table (str): The name of the table to search.
        primary_key: The name of primary key
        value: value of key pair from args

    Returns:
        dict or None: The matching entry or None if not found.
    """
    for log in mock_database[table]:
        if log.get(primary_key) == value:
            return log
    return None
