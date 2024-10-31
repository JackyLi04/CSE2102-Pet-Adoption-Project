# Sample data storage for scheduled visits (in-memory for now)
visits = []

def schedule_visit_helper(pet_id, user_id, visit_time):
    # Simulate visit scheduling logic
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
