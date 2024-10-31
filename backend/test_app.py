import pytest
from flask import json
from main import app  # Make sure to import your Flask app
from mock_database import mock_database

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_error_logs(client):
    response = client.get('/api/admin/logs?action=read&table=error_logs')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)  # Check if the response is a list
    assert len(data) == len(mock_database['error_logs'])  # Check if the response length matches mock data

def test_get_submission_statuses(client):
    response = client.get('/api/admin/statuses?action=read&table=application_statuses')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)  # Check if the response is a list
    assert len(data) == len(mock_database['application_statuses'])  # Check if the response length matches mock data

def test_post_db_query_create_error_log(client):
    query_data = {
        "action": "create",
        "table": "error_logs",
        "error_message": "New error occurred",
        "severity_level": "info",
        "user_id": 103
    }
    response = client.post('/api/admin/db_query', json=query_data)
    assert response.status_code == 201  # Check if the entry was created successfully
    data = json.loads(response.data)
    assert data['message'].startswith('success | new entry in')  # Check the success message

    # Verify the new entry is in the mock database
    assert len(mock_database['error_logs']) == 3  # Check the number of error logs
    assert mock_database['error_logs'][-1]['error_message'] == "New error occurred"

def test_post_db_query_invalid_table(client):
    query_data = {
        "action": "create",
        "table": "invalid_table",  # Invalid table
        "error_message": "New error occurred",
        "severity_level": "info",
        "user_id": 103
    }
    response = client.post('/api/admin/db_query', json=query_data)
    assert response.status_code == 404  # Check if the table not found error is returned

def test_post_db_query_no_arguments(client):
    query_data = {
        "action": "create",
        "table": "error_logs"
    }
    response = client.post('/api/admin/db_query', json=query_data)
    assert response.status_code == 400  # Check for failure due to no arguments

def test_update_error_log(client):
    update_data = {
        "action": "update",
        "table": "error_logs",
        "error_id": 1,  # The primary key to update
        "error_message": "Updated error message"
    }
    response = client.post('/api/admin/db_query', json=update_data)
    assert response.status_code == 200  # Check if the update was successful
    data = json.loads(response.data)
    assert data['message'].startswith('success | updated entry from')  # Check the success message

    # Verify the update
    updated_entry = next(log for log in mock_database['error_logs'] if log['error_id'] == 1)
    assert updated_entry['error_message'] == "Updated error message"

def test_delete_error_log(client):
    delete_data = {
        "action": "delete",
        "table": "error_logs",
        "error_id": 2  # The primary key to delete
    }
    response = client.post('/api/admin/db_query', json=delete_data)
    assert response.status_code == 200  # Check if the delete was successful
    data = json.loads(response.data)
    assert data['message'].startswith('success | deleted from')  # Check the success message

    # Verify the delete
    assert len(mock_database['error_logs']) == 2  # Check the number of error logs after deletion

# ---ALEX ADMIN TEST--- #
def test_get_application_forms(client):
    '''Test the functionality of get_application_forms'''
    response = client.get('/api/admin/application_forms?action=read&table=application_statuses')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)  # Check if the response is a list
    assert len(data) == len(mock_database['application_statuses'])  # Check if the response length matches mock data

def test_get_form_by_id(client):
    '''Test functionality of getting id'''
    application_id = 1
    response = client.get(f'/api/admin/application_forms/{application_id}?action=read&table=application_statuses')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data[0] == mock_database["application_statuses"][0]

def test_del_form(client):
    '''Test deleting the form from the database'''
    delete_data = {
            "action": "delete",
            "table": "application_statuses",
            "application_id": 1  # The primary key to delete
        }
    response = client.post('/api/admin/db_query', json=delete_data)
    assert response.status_code == 200  # Check if the delete was successful
    data = json.loads(response.data)
    assert data['message'].startswith('success | deleted from')  # Check the success message
    assert len(mock_database['application_statuses']) == 1  # Check the number of error logs after deletion


def test_get_form_status(client):
    '''Test getting the status of a form'''
    application_id = 1
    response = client.get(f'/api/admin/application_forms/{application_id}/status?action=read&table=application_statuses')
    assert response.status_code == 200
    data = json.loads(response.data)
    print(data)
    assert data[0]['status'] == mock_database["application_statuses"][0]['status']  # Expected entry

if __name__ == '__main__':
    pytest.main()