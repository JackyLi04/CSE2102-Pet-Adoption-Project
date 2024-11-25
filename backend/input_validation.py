from functools import wraps

# Define your table schemas or validation rules here
TABLE_SCHEMAS = {
    'error_logs':{
        'error_id': 'INTEGER NOT NULL',
        'timestamp': 'TEXT',
        'error_message': 'TEXT',
        'severity_level': 'TEXT', 
        'user_id': 'INTEGER'
    },
    'pets': {
        'pet_id': 'INTEGER NOT NULL',
        'user_id': 'INTEGER',
        'name': 'TEXT NOT NULL',
        'age': 'INTEGER',
        'species': 'TEXT NOT NULL',
        'breed': 'TEXT',
        'status': 'TEXT NOT NULL'
    },
    'users': {
        'user_id': 'INTEGER NOT NULL',
        'username': 'TEXT NOT NULL',
        'password': 'TEXT NOT NULL',
        'data': 'TEXT',
    },
    'applications': {
        'application_id': 'INTEGER NOT NULL',
        'user_id': 'INTEGER NOT NULL',
        'questionnaire': 'TEXT',
        'status': 'TEXT',
        'last_updated': 'TEXT',
        'comments': 'TEXT'
    },
    'visits': {
        'visit_id': 'INTEGER NOT NULL',
        'visit_time': 'TEXT NOT NULL',
        'user_id': 'INTEGER NOT NULL',
        'pet_id': 'INTEGER NOT NULL',
        'status': 'TEXT NOT NULL',
    }
}

def validate_input(table, args=None):
    """Validates input data against the table schema"""
    if table not in TABLE_SCHEMAS:
        raise ValueError(f"Unknown table: {table}")

    schema = TABLE_SCHEMAS[table]
    errors = []

    if args is None:
        return

    for column, value in args.items():
        if column not in schema:
            errors.append(f"Invalid column: {column}")
        else:
            expected_type = schema[column]
            if expected_type == 'TEXT NOT NULL' and not isinstance(value, str):
                errors.append(f"Column '{column}' should be of type TEXT")
            elif expected_type == 'INTEGER NOT NULL' and not isinstance(value, int):
                errors.append(f"Column '{column}' should be of type INTEGER")

    if errors:
        raise ValueError("Validation errors: " + "; ".join(errors))

def verify_input(func):
    """Decorator to validate the input for CRUD operations"""
    @wraps(func)
    def wrapper(table, args, *args_passed, **kwargs):
        try:
            validate_input(table, args)
        except ValueError as e:
            return {'message': f'Validation error | {str(e)}'}, 405
        
        return func(table, args, *args_passed, **kwargs)

    return wrapper
