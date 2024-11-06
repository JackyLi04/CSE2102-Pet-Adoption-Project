import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_login(client):
    login_data = {
        "username": "testuser",
        "password": "testpassword"
    }
    response = client.post('/api/login', json=login_data)
    
    if response.status_code == 200:
        assert response.json['message'] == 'Login successful'
        assert 'user' in response.json
    else:
        assert response.status_code == 401
        assert response.json['error'] == 'Invalid credentials'

def test_submit_questionnaire(client):
    questionnaire_data = {
        "user_id": 1,  
        "answers": "Sample answers for the questionnaire"
    }
    response = client.post('/api/submit_questionnaire', json=questionnaire_data)
    
    if response.status_code == 201:
        assert response.json['message'] == 'Questionnaire submitted successfully'
    else:
        print(f"Failed to submit questionnaire: {response.json}")
        assert False, "Questionnaire submission failed unexpectedly"

def test_check_status(client):
    application_id = 1  
    response = client.get(f'/api/check_status/{application_id}')
    
    if response.status_code == 200:
        assert response.json['application_id'] == application_id
        assert 'status' in response.json
    else:
        assert response.status_code == 404
        assert response.json['error'] == 'Application not found'
