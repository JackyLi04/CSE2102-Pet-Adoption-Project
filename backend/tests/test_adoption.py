"""Tests API calls of adopting pet routes"""

import pytest
from flask import json
from main import app
from mock_database import mock_database

def test_submit_questionnaire():
    """Tests API call for submitting an adoption questionnaire.

    Asserts that status code returns with success when given proper format of query parameters.
    Asserts that a new entry is created in the applications table.
    """
    
    query_data = {
        "action": "create",
        "table": "applications",
        "questionnaire": {"answers": ["Yes", "No", "Yes"]},
        "user_id": 203
    }

    response = app.test_client().post('/api/adoption/db_query', json=query_data)
    assert response.status_code == 201

    data = json.loads(response.data)
    assert data['message'].startswith('success | new entry in')

    assert len(mock_database['applications']) == 3
    assert mock_database['applications'][-1]['questionnaire']['answers'] == ["Yes", "No", "Yes"]

def test_check_application_status():
    """Tests API call for checking the status of an adoption application.

    Asserts that the status code returns with success when checking a valid application ID.
    Asserts that the application status is returned properly.
    """
    
    response = app.test_client().get('/api/adoption/status?action=read&table=applications&application_id=1')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data['application_id'] == 1
    assert data['status'] == 'submitted'
