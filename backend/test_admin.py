"""Tests API calls of admin routes"""

import pytest
from flask import json
from main import app
from mock_database import mock_database

def test_get_error_logs():
    """Tests API call of admin rotue related to getting error logs
    
    Asserts that status code returns with sucess 
    when given proper format of query parameters

    Asserts that list of matched entries is returned and that it just
    returns all error logs asa no filters were passed

    Args:
        test_client (FlaskClient): test GET request
    """
    response = app.test_client().get('/api/admin/logs?action=read&table=error_logs')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) == len(mock_database['error_logs'])

def test_get_submission_statuses():
    """Tests API call of admin route related to getting submission statuses
    
    Asserts that status code returns with sucess 
    when given proper format of query parameters

    Asserts that list of matched entries is returned and that it just
    returns all error logs asa no filters were passed
    """
    response = app.test_client().get('/api/admin/statuses?action=read&table=application_statuses')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) == len(mock_database['application_statuses'])

def test_post_db_query_create_error_log():
    """Tests API call of admin route related to creating new entries in database

    Asserts that both status code and message are sucessful when 
    given proper format of query parameters

    Asserts that new entry is database by checking number of error logs
    and if the last recorded entry in the database contains expected message
    """

    query_data = {
        "action": "create",
        "table": "error_logs",
        "error_message": "New error occurred",
        "severity_level": "info",
        "user_id": 103
    }

    response = app.test_client().post('/api/admin/db_query', json=query_data)
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['message'].startswith('success | new entry in')

    assert len(mock_database['error_logs']) == 3
    assert mock_database['error_logs'][-1]['error_message'] == "New error occurred"

def test_post_db_query_invalid_table():
    """Tests API call of admin route related to creating new entries in database

    Asserts that status code is error when trying to pass improper table
    not found in database
    """

    query_data = {
        "action": "create",
        "table": "invalid_table",
        "error_message": "New error occurred",
        "severity_level": "info",
        "user_id": 103
    }

    response = app.test_client().post('/api/admin/db_query', json=query_data)
    assert response.status_code == 404

def test_post_db_query_no_arguments():
    """Tests API call of admin route related to creating new entries in database

    Asserts that status code is error when trying to pass improper amount of args
    besides the required two
    """

    query_data = {
        "action": "create",
        "table": "error_logs"
    }

    response = app.test_client().post('/api/admin/db_query', json=query_data)
    assert response.status_code == 400

def test_update_error_log():
    """Tests API call of admin route related to updating entries in database

    Asserts that both status code and message are sucessful when 
    given proper format of query parameters

    Asserts that entry that shares primary id value 1 is updated
    """

    update_data = {
        "action": "update",
        "table": "error_logs",
        "error_id": 1,
        "error_message": "Updated error message"
    }

    response = app.test_client().post('/api/admin/db_query', json=update_data)
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data['message'].startswith('success | updated entry from')

    updated_entry = next(log for log in mock_database['error_logs'] if log['error_id'] == 1)
    assert updated_entry['error_message'] == "Updated error message"

def test_delete_error_log():
    """Tests API call of admin route related to deleting entires in database

    Asserts that both status code and message are sucessful when 
    given proper format of query parameters

    Asserts that entry that shares primary id value 2 is deleted, should be 3
    entries before deletion since previous test added to error_log table.
    """

    delete_data = {
        "action": "delete",
        "table": "error_logs",
        "error_id": 2
    }

    response = app.test_client().post('/api/admin/db_query', json=delete_data)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['message'].startswith('success | deleted from')

    assert len(mock_database['error_logs']) == 2

if __name__ == '__main__':
    pytest.main()
