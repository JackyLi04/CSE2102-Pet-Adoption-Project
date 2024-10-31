# Sample data for pets
pets_data = [
    {"pet_id": 1, "name": "Buddy", "breed": "Labrador", "age": 3, "location": "New York"},
    {"pet_id": 2, "name": "Max", "breed": "Labrador", "age": 4, "location": "New York"},
    # Add more sample pet entries as needed
]

def filter_pets_helper(breed, age, location):
    # Filter pets based on provided criteria
    filtered_pets = [
        pet for pet in pets_data
        if (breed is None or pet["breed"] == breed) and
           (age is None or pet["age"] == age) and
           (location is None or pet["location"] == location)
    ]
    return {"pets": filtered_pets}

def get_pet_details_helper(pet_id):
    # Find pet by ID and return details, or None if not found
    pet = next((pet for pet in pets_data if pet["pet_id"] == pet_id), None)
    return pet if pet else {"error": "Pet not found"}
