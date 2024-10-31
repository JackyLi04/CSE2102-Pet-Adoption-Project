"""Blueprint module for handling visit-related API endpoints."""

from flask import Blueprint, jsonify, request
from helper_visit import schedule_visit_helper  # Import the helper function

visits_blueprint = Blueprint("visits", __name__)

@visits_blueprint.route("/schedule", methods=["POST"])
def schedule_visit():
    """Endpoint to schedule a visit for a pet.

    Expects a JSON payload with 'pet_id', 'user_id', and 'visit_time' fields.

    Returns:
        Response: JSON object containing the scheduled visit details with status code 201
                  if the scheduling is successful or an error message with status code 400 
                  if required fields are missing.
    """
    data = request.get_json()
    pet_id = data.get("pet_id")
    user_id = data.get("user_id")
    visit_time = data.get("visit_time")

    if not pet_id or not user_id or not visit_time:
        return jsonify({"error": "pet_id, user_id, and visit_time are required"}), 400

    # Use the helper function to schedule the visit
    visit = schedule_visit_helper(pet_id, user_id, visit_time) 
    return jsonify(visit), 201
