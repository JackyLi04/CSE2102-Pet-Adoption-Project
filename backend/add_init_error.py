"""Add a error to the database"""

from db_crud.create import db_create

def add_error():
    '''Creates a layout to add a new error to the database for initial searching'''
    # Define the JSON payload for the new error
    app_data = {
    'timestamp': '12:22:22',
    'error_message': 'big bad',
    'severity_level': 10,
    'user_id': 4
    }

    # Call the CRUD main function with the provided data
    result, status_code = db_create('error_logs',app_data)

    # Print the result and status for debugging
    print(f"Result: {result}, Status Code: {status_code}")

if __name__ == "__main__":
    add_error()
