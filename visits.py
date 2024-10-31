from flask import Blueprint, jsonify, request
from helper_visit import schedule_visit_helper  # Import the helper function

visits_blueprint = Blueprint("visits", __name__)

@visits_blueprint.route("/schedule", methods=["POST"])
def schedule_visit():
    data = request.get_json()
    pet_id = data.get("pet_id")
    user_id = data.get("user_id")
    visit_time = data.get("visit_time")

    if not pet_id or not user_id or not visit_time:
        return jsonify({"error": "pet_id, user_id, and visit_time are required"}), 400

    # Use the helper function to schedule the visit
    visit = schedule_visit_helper(pet_id, user_id, visit_time)
    
    return jsonify(visit), 201

