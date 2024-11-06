"""Tests API calls of admin routes"""
import pytest
from flask import json
from app import app
import sqlite3

#connect database
connection = sqlite3.connect('app_database.db')
cursor = connection.cursor()

def test_get_error_logs():
    """Tests API call of admin rotue related to getting error logs
    
    Asserts that status code returns with sucess 
    when given proper format of query parameters

    Asserts that list of matched entries is returned and that it just
    returns all error logs asa no filters were passed

    Args:
        test_client (FlaskClient): test GET request
    """
    response = app.test_client().get('/api/admin/logs?action=read&table=error_logs&user_id=102')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) == 2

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

    assert len(mock_database['error_logs']) == 4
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
    """Tests API call of admin route related to deleting entries in database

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

    assert len(mock_database['error_logs']) == 3


# ---ALEX ADMIN TEST--- #
def test_get_application_forms():
    '''Test the functionality of get_application_forms'''
    response = app.test_client().get('/api/admin/application_forms?action=read&table=application_statuses')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)  # Check if the response is a list
    assert len(data) == len(mock_database['application_statuses'])  # Check if the response length matches mock data

def test_get_form_by_id():
    '''Test functionality of getting id'''
    application_id = 1
    response = app.test_client().get(f'/api/admin/application_forms/{application_id}?action=read&table=application_statuses')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data[0] == mock_database["application_statuses"][0]

def test_del_form():
    '''Test deleting the form from the database'''
    delete_data = {
            "action": "delete",
            "table": "application_statuses",
            "application_id": 1  # The primary key to delete
        }
    response = app.test_client().post('/api/admin/db_query', json=delete_data)
    assert response.status_code == 200  # Check if the delete was successful
    data = json.loads(response.data)
    assert data['message'].startswith('success | deleted from')  # Check the success message
    assert len(mock_database['application_statuses']) == 1  # Check the number of error logs after deletion


def test_get_form_status():
    '''Test getting the status of a form'''
    application_id = 1
    response = app.test_client().get(f'/api/admin/application_forms/{application_id}/status?action=read&table=application_statuses')
    assert response.status_code == 200
    data = json.loads(response.data)
    print(data)
    assert data[0]['status'] == mock_database["application_statuses"][0]['status']  # Expected entry

if __name__ == '__main__':
    pytest.main()