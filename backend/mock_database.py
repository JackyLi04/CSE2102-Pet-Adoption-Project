"""Mock data"""

mock_database = {
    "error_logs": [
        {
            "error_id": 1,
            "timestamp": "2024-10-30 12:35:00",
            "error_message": "Null pointer exception in Adopter module",
            "severity_level": "error",
            "user_id": 102
        },
        {
            "error_id": 2,
            "timestamp": "2024-10-30 12:45:00",
            "error_message": "Database connection timeout",
            "severity_level": "warning",
            "user_id": 102
        },
        {
            "error_id": 3,
            "timestamp": "2024-10-30 12:50:00",
            "error_message": ":(",
            "severity_level": "warning",
            "user_id": 101
        }
    ],
    "application_statuses": [
        {
            "application_id": 1,
            "user_id": 201,
            "status": "pending",
            "last_updated": "2024-10-29 10:20:00",
            "comments": "Initial review pending; questionnaire submitted."
        },
        {
            "application_id": 2,
            "user_id": 202,
            "status": "approved",
            "last_updated": "2024-10-29 15:45:00",
            "comments": "Questionnaire approved; adopter qualifies."
        }
    ],
    "pets": [
        {
            "pet_id": 301,
            "user_id": None,
            "name": "Buddy",
            "species": "Dog",
            "breed": "Golden Retriever",
            "age": 3,
            "status": "Available"
        },
        {
            "pet_id": 302,
            "user_id": 3,
            "name": "Whiskers",
            "species": "Cat",
            "breed": "Siamese",
            "age": 2,
            "status": "Adopted"
        }
    ],
    "users": [
        {
            "user_id": 3,
            "username": "user1",
            "password": "password123",
            "data": "User 1 data"
        },
        {
            "user_id": 1,
            "username": "user2",
            "password": "password456",
            "data": "User 2 data"
        }
    ],
    "applications": [
        {
            "application_id": 1,
            "user_id": 201,
            "questionnaire": {"answers": ["Yes", "No", "Yes"]},
            "status": "submitted",
            "last_updated": "2024-10-29 12:00:00"
        },
        {
            "application_id": 2,
            "user_id": 202,
            "questionnaire": {"answers": ["No", "Yes", "Yes"]},
            "status": "approved",
            "last_updated": "2024-10-30 09:00:00"
        }
    ]
}
