import React, { useState, useEffect } from 'react';
import { Row, Col, Spinner, Alert } from 'react-bootstrap';
import PetCard from '../components/PetCard';
import './PetList.css'

interface Pet {
  pet_id: number;
  user_id: number;
  name: string;
  species: string;
  breed: string | null;
  age: number | null;
  status: string;
}

const PetList: React.FC = () => {
  const [pets, setPets] = useState<Pet[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchPets = async () => {
      try {
        const response = await fetch('/api/read_pets');
        if (!response.ok) {
          throw new Error('Failed to fetch pets.');
        }
        const data = await response.json();
        setPets(data);
      }catch (err: unknown) {
          // Check if the error is an instance of Error to access the message
          if (err instanceof Error) {
            setError(err.message);
          } else {
            setError('An unexpected error occurred');
          }
      } finally {
        setLoading(false);
      }
    };

    fetchPets();
  }, []);

  if (loading) return <Spinner animation="border" variant="primary" />;
  if (error) return <Alert variant="danger">{error}</Alert>;

  return (
    <div className="full-width-container mt-4">
      <h2 className="text-center mb-4 page-title">Every Pet Deserves a Loving Home,</h2><h2 className="page-title2">Adopt a Pet Today!</h2>
      <Row className="g-4 d-flex flex-wrap justify-content-center">
        {pets.map((pet) => (
          <Col key={pet.pet_id} className="d-flex justify-content-center">
            <PetCard pet={pet} />
          </Col>
        ))}
      </Row>
    </div>
  );
};

export default PetList;