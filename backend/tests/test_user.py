"""Tests API calls of user routes"""

import pytest
from flask import json
from main import app
from mock_database import mock_database

def test_login_success():
    """Tests API call for logging in a user with valid credentials.

    Asserts that status code returns with success when the username and password are valid.
    Asserts that the correct user data is returned.
    """
    
    query_data = {
        "username": "user1",
        "password": "password123"
    }

    response = app.test_client().post('/api/login', json=query_data)
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data['status'] == 'success'
    assert data['user_data'] == 'User 1 data'

def test_login_invalid_credentials():
    """Tests API call for logging in a user with invalid credentials.

    Asserts that status code returns with an error when the password is incorrect.
    Asserts that a failure message is returned.
    """
    
    query_data = {
        "username": "user1",
        "password": "wrongpassword"
    }

    response = app.test_client().post('/api/login', json=query_data)
    assert response.status_code == 401

    data = json.loads(response.data)
    assert data['status'] == 'fail'
    assert data['message'] == 'Invalid credentials'
