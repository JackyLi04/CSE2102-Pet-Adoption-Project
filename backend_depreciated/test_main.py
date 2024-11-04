"""Test Cases for all sequence 1 and 2 API calls."""
import pytest
from main import app

@pytest.fixture
def test_client():
    """Set up the test client for each test."""
    app.testing = True
    with app.test_client() as client:
        yield client

def test_index(test_client):
    """Test the root endpoint to ensure it returns a 200 status code."""
    response = test_client.get("/")
    assert response.status_code == 200

def test_filter_pets(test_client):
    """Test the /api/pets/filter endpoint for filtering pets by breed, age, and location."""
    response = test_client.post("/api/pets/filter", json={
        "breed": "Labrador",
        "age": 3,
        "location": "New York"
    })
    assert response.status_code == 200
    json_data = response.get_json()
    assert "pets" in json_data
    assert len(json_data["pets"]) > 0
    for pet in json_data["pets"]:
        assert pet["breed"] == "Labrador"
        assert pet["age"] == 3
        assert pet["location"] == "New York"

def test_get_pet_details_valid(test_client):
    """Test the /api/pets/details/<int:pet_id> endpoint for a valid pet ID."""
    response = test_client.get("/api/pets/details/1")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["pet_id"] == 1
    assert json_data["name"] == "Buddy"

def test_get_pet_details_invalid(test_client):
    """Test the /api/pets/details/<int:pet_id> endpoint for an invalid pet ID."""
    response = test_client.get("/api/pets/details/999")  # Assuming 999 doesn't exist
    assert response.status_code == 404
    json_data = response.get_json()
    assert "error" in json_data
    assert json_data["error"] == "Pet not found"

def test_schedule_visit(test_client):
    """Test the /api/visits/schedule endpoint to schedule a visit for a pet."""
    response = test_client.post("/api/visits/schedule", json={
        "pet_id": 1,
        "user_id": 1,
        "visit_time": "2023-10-30T14:30:00"
    })
    assert response.status_code == 201
    json_data = response.get_json()
    assert "visit_id" in json_data
