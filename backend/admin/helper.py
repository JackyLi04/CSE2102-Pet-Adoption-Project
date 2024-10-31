from flask import abort

from mock_database import mock_database

def db_application_statuses(args):
    args = args.to_dict()
    if not args:
        return mock_database["application_statuses"]
    
    filtered = []
    for log in mock_database["application_statuses"]:
        match = True

        for key, value in args.items():
            if log.get(key) != value:
                match = False
                break
        
        if match:
            filtered.append(log)
    
    return filtered
                

def db_error_logs(args):
    args = args.to_dict()
    if not args:
        return mock_database["error_logs"]
    
    filtered = []
    for log in mock_database["error_logs"]:
        match = True

        for key, value in args.items():
            if log.get(key) != value:
                match = False
                break
        
        if match:
            filtered.append(log)
    
    return filtered

def db_custom(args):
    if not args:
        return mock_database

    action = args.get('action')
    table = args.get('table')
    excluded_args = ['action', 'table']

    if table not in mock_database:
        return None
    
    if action == 'create':
        new_entry = {}

        for key, value in args.items():
            if key not in excluded_args:
                new_entry[key] = value
        
        mock_database[table].append(new_entry)

        return None

    if action == 'read':
        filters = {}
        filtered = {}

        for key, value in args.items():
            if key not in excluded_args:
                filters[key] = value
        
        if not filters:
            return mock_database[table]
        else: 
            for log in mock_database[table]:
                match = True
                
                for key, value in filters.items():
                    if log.get(key) != value:
                        match = False
                        break
        
                if match:
                    filtered[key] = value
            
            return filtered
    
    if action == 'update':
        entry_id = args.get('id')
        if not entry_id:
            return {'error': 'invalid id'}

        entry = None
        for log in mock_database[table]:
            if log.get('id') == entry_id:
                entry = log
                break
        
        if entry:
            for key, value in args.items():
                if key not in excluded_args:
                    entry[key] = value
        else:
            return {'error': 'entry not found'}

    if action == 'delete':
        entry_id = args.get('id')
        if not entry_id:
            return {'error': 'invalid id'}
        
        entry = None
        for log in mock_database[table]:
            for key, value in filters.items():
                if log.get(key) == value:
                    entry = log
                    break
        
        if entry:
            mock_database[table].remove(entry)
            return {'sucess': 'removed'}
        else:
            return {'error': 'invalid id'}

    return {'error': 'critical'}
