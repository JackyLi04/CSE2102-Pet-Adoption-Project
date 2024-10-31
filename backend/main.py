"""Main application file for setting up routes."""

from flask import Flask, jsonify, request
from helper_pets import filter_pets_helper, get_pet_details_helper
from helper_visit import schedule_visit_helper

app = Flask(__name__)

@app.route("/")
def index():
    """Root endpoint that returns a welcome message."""
    return jsonify({"message": "Welcome to the API!"}), 200

@app.route("/api/pets/filter", methods=["POST"])
def filter_pets():
    """Filter pets based on provided criteria (breed, age, location)."""
    data = request.get_json()
    breed = data.get("breed")
    age = data.get("age")
    location = data.get("location")

    # Use the helper function to filter pets
    filtered_pets = filter_pets_helper(breed, age, location)
    return jsonify(filtered_pets), 200

@app.route("/api/pets/details/<int:pet_id>", methods=["GET"])
def get_pet_details(pet_id):
    """Get details for a specific pet by ID."""
    pet_details = get_pet_details_helper(pet_id)

    if "error" in pet_details:
        return jsonify(pet_details), 404
    return jsonify(pet_details), 200

@app.route("/api/visits/schedule", methods=["POST"])
def schedule_visit():
    """Schedule a visit for a pet."""
    data = request.get_json()
    pet_id = data.get("pet_id")
    user_id = data.get("user_id")
    visit_time = data.get("visit_time")

    if not pet_id or not user_id or not visit_time:
        return jsonify({"error": "pet_id, user_id, and visit_time are required"}), 400

    # Use the helper function to schedule the visit
    visit = schedule_visit_helper(pet_id, user_id, visit_time)
    return jsonify(visit), 201

if __name__ == "__main__":
    app.run(debug=True)

