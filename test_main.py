import unittest
from main import app

class ApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)

    # Test for filtering pets
    def test_filter_pets(self):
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

    # Test for getting pet details with a valid pet_id
    def test_get_pet_details_valid(self):
        response = self.app.get("/api/pets/details/1")
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertEqual(json_data["pet_id"], 1)
        self.assertEqual(json_data["name"], "Buddy")

    # Test for getting pet details with an invalid pet_id
    def test_get_pet_details_invalid(self):
        response = self.app.get("/api/pets/details/999")  # Assuming 999 doesn't exist
        self.assertEqual(response.status_code, 404)
        json_data = response.get_json()
        self.assertIn("error", json_data)
        self.assertEqual(json_data["error"], "Pet not found")

    # Test for scheduling a visit (from the `visits` functionality)
    def test_schedule_visit(self):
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
