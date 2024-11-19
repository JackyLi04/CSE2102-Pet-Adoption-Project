import React from 'react';
import { Card } from 'react-bootstrap';
import '../pages/PetList.css'

interface Pet {
  pet_id: number;
  user_id: number;
  name: string;
  species: string;
  breed: string | null;
  age: number | null;
  status: string;
}

interface PetCardProps {
  pet: Pet;
}

const PetCard: React.FC<PetCardProps> = ({ pet }) => {
  return (
    <Card className = "pet-card">
      <Card.Body>
        <Card.Title>{pet.name}</Card.Title>
        <Card.Text>
          <strong>Species:</strong> {pet.species}
          <br />
          <strong>Breed:</strong> {pet.breed ?? 'Unknown'}
          <br />
          <strong>Age:</strong> {pet.age !== null ? `${pet.age} years` : 'Unknown'}
          <br />
          <strong>Status:</strong> {pet.status}
          <br />
          <strong>User ID:</strong> {pet.user_id}
        </Card.Text>
      </Card.Body>
    </Card>
  );
};

export default PetCard;