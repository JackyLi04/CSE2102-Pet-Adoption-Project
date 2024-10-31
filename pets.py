# pets.py
from flask import Blueprint, jsonify, request
from helper_pets import filter_pets_helper, get_pet_details_helper

pets_blueprint = Blueprint("pets", __name__)

@pets_blueprint.route("/filter", methods=["POST"])
def filter_pets():
    data = request.get_json()
    breed = data.get("breed")
    age = data.get("age")
    location = data.get("location")

    # Use the helper function to filter pets
    filtered_pets = filter_pets_helper(breed, age, location)
    return jsonify(filtered_pets), 200

@pets_blueprint.route("/details/<int:pet_id>", methods=["GET"])
def get_pet_details(pet_id):
    # Use the helper function to get pet details
    pet_details = get_pet_details_helper(pet_id)
    
    if "error" in pet_details:
        return jsonify(pet_details), 404
    return jsonify(pet_details), 200