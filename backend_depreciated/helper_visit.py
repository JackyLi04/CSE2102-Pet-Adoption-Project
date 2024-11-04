"""Helper module for visit scheduling functionality."""

# Sample data storage for scheduled visits (in-memory for now)
visits = []

def schedule_visit_helper(pet_id, user_id, visit_time):
    """Schedules a visit for a pet with the specified details.

    Args:
        pet_id (int): The ID of the pet for the visit.
        user_id (int): The ID of the user scheduling the visit.
        visit_time (str): The scheduled time for the visit.

    Returns:
        dict: A dictionary containing details of the scheduled visit.
    """
    visit_id = len(visits) + 1
    new_visit = {
        "visit_id": visit_id,
        "pet_id": pet_id,
        "user_id": user_id,
        "visit_time": visit_time,
        "status": "Scheduled"
    }
    visits.append(new_visit)
    return new_visit

