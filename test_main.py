"""Test Cases for all sequence 1 and 2 API calls."""
import unittest
from main import app

class ApiTestCase(unittest.TestCase):
    """Test suite for API endpoints related to pets and visits."""

    def setUp(self):
        """Set up the test client for each test."""
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        """Test the root endpoint to ensure it returns a 200 status code."""
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)

    def test_filter_pets(self):
        """Test the /api/pets/filter endpoint for filtering pets by breed, age, and location."""
        response = self.app.post("/api/pets/filter", json={
            "breed": "Labrador",
            "age": 3,
            "location": "New York"
        })
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertIn("pets", json_data)
        self.assertGreater(len(json_data["pets"]), 0)
        for pet in json_data["pets"]:
            self.assertEqual(pet["breed"], "Labrador")
            self.assertEqual(pet["age"], 3)
            self.assertEqual(pet["location"], "New York")

    def test_get_pet_details_valid(self):
        """Test the /api/pets/details/<int:pet_id> endpoint for a valid pet ID."""
        response = self.app.get("/api/pets/details/1")
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertEqual(json_data["pet_id"], 1)
        self.assertEqual(json_data["name"], "Buddy")

    def test_get_pet_details_invalid(self):
        """Test the /api/pets/details/<int:pet_id> endpoint for an invalid pet ID."""
        response = self.app.get("/api/pets/details/999")  # Assuming 999 doesn't exist
        self.assertEqual(response.status_code, 404)
        json_data = response.get_json()
        self.assertIn("error", json_data)
        self.assertEqual(json_data["error"], "Pet not found")

    def test_schedule_visit(self):
        """Test the /api/visits/schedule endpoint to schedule a visit for a pet."""
        response = self.app.post("/api/visits/schedule", json={
            "pet_id": 1,
            "user_id": 1,
            "visit_time": "2023-10-30T14:30:00"
        })
        self.assertEqual(response.status_code, 201)
        json_data = response.get_json()
        self.assertIn("visit_id", json_data)

if __name__ == "__main__":
    unittest.main()
