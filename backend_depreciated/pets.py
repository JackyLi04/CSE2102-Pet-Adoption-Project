"""Blueprint module for handling pet-related API endpoints."""

from flask import Blueprint, jsonify, request
from helper_pets import filter_pets_helper, get_pet_details_helper

pets_blueprint = Blueprint("pets", __name__)

@pets_blueprint.route("/filter", methods=["POST"])
def filter_pets():
    """Endpoint to filter pets based on breed, age, and location.

    Expects a JSON payload with optional 'breed', 'age', and 'location' fields.

    Returns:
        Response: JSON list of filtered pets, status code 200.
    """
    data = request.get_json()
    breed = data.get("breed")
    age = data.get("age")
    location = data.get("location")

    # Use the helper function to filter pets
    filtered_pets = filter_pets_helper(breed, age, location)
    return jsonify(filtered_pets), 200

@pets_blueprint.route("/details/<int:pet_id>", methods=["GET"])
def get_pet_details(pet_id):
    """Endpoint to retrieve details for a specific pet.

    Args:
        pet_id (int): The ID of the pet to retrieve.

    Returns:
        Response: JSON object with pet details, status code 200 if found,
                  or an error message with status code 404 if not found.
    """
    # Use the helper function to get pet details
    pet_details = get_pet_details_helper(pet_id)   
    if "error" in pet_details:
        return jsonify(pet_details), 404
    return jsonify(pet_details), 200
