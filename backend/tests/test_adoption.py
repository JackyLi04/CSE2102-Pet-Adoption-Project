"""Tests API calls of adopting pet routes"""

import pytest
from flask import json
from backend.main import app
from backend.mock_database import mock_database

def test_submit_questionnaire():
    """Tests API call for submitting an adoption questionnaire.

    Asserts that status code returns with success when given proper format of query parameters.
    Asserts that a new entry is created in the applications table.
    """
    query_data = {
        "username": "user1",
        "questionnaire": {"answers": ["Yes", "No", "Yes"]}
    }

    response = app.test_client().post('/api/submit_questionnaire', json=query_data)
    assert response.status_code == 200

    data = json.loads(response.data)
    assert 'application_id' in data
    assert data['status'] == 'submitted'

    application_id = data['application_id']
    application = next(
    (
        app for app in mock_database['applications']
        if app['application_id'] == application_id
    ),
    None
)
    assert application is not None
    assert application['status'] == 'submitted'
    assert application['questionnaire'] == query_data['questionnaire']

def test_check_application_status():
    """Tests API call for checking the status of an adoption application.

    Asserts that the status code returns with success when checking a valid application ID.
    Asserts that the application status is returned properly.
    """
    application_id = 1
    response = app.test_client().get(f'/api/check_status/{application_id}')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert 'application_id' in data
    assert data['status'] == mock_database['applications'][0]['status']

def test_check_application_status_not_found(client):
    """Tests API call to check the status of a non-existent adoption application."""
    response = client.get('/api/check_status/9999')
    assert response.status_code == 404

    data = json.loads(response.data)
    assert 'error' in data
    assert data['error'] == 'Application not found'
