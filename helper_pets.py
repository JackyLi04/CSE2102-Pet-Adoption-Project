"""Helper functions for filtering pets and retrieving pet details."""

# Sample data for pets
pets_data = [
    {"pet_id": 1, "name": "Buddy", "breed": "Labrador", "age": 3, "location": "New York"},
    {"pet_id": 2, "name": "Max", "breed": "Labrador", "age": 4, "location": "New York"},
    # Add more sample pet entries as needed
]

def filter_pets_helper(breed, age, location):
    """Filter pets based on breed, age, and location criteria.

    Args:
        breed (str): The breed of the pet to filter by (optional).
        age (int): The age of the pet to filter by (optional).
        location (str): The location of the pet to filter by (optional).

    Returns:
        dict: A dictionary containing a list of pets matching the specified criteria.
    """
    filtered_pets = [
        pet for pet in pets_data
        if (breed is None or pet["breed"] == breed) and
           (age is None or pet["age"] == age) and
           (location is None or pet["location"] == location)
    ]
    return {"pets": filtered_pets}

def get_pet_details_helper(pet_id):
    """Retrieve details of a pet by its ID.

    Args:
        pet_id (int): The ID of the pet to retrieve.

    Returns:
        dict: A dictionary with pet details if found, or an error message if not.
    """
    pet = next((pet for pet in pets_data if pet["pet_id"] == pet_id), None)
    return pet if pet else {"error": "Pet not found"}
