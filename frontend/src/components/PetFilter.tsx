import React, { useState } from 'react';
import { Form, Row, Col, Button } from 'react-bootstrap';

interface PetFilterProps {
  onFilterChange: (filters: {
    species: string;
    breed: string;
    age: number | null;
    status: string;
  }) => void;
}

const PetFilter: React.FC<PetFilterProps> = ({ onFilterChange }) => {
  const [species, setSpecies] = useState<string>('');
  const [breed, setBreed] = useState<string>('');
  const [age, setAge] = useState<number | null>(null);
  const [status, setStatus] = useState<string>('');

  const handleFilterChange = () => {
    onFilterChange({ species, breed, age, status });
  };

  const handleClearFilters = () => {
    setSpecies('');
    setBreed('');
    setAge(null);
    setStatus('');
    onFilterChange({ species: '', breed: '', age: null, status: '' });
  };

  return (
    <Form className="mb-4">
      <Row>
        <Col md={3}>
          <Form.Group controlId="filterSpecies">
            <Form.Label>Species</Form.Label>
            <Form.Control
              type="text"
              placeholder="Enter species"
              value={species}
              onChange={(e) => {
                setSpecies(e.target.value);
                handleFilterChange();
              }}
            />
          </Form.Group>
        </Col>
        <Col md={3}>
          <Form.Group controlId="filterBreed">
            <Form.Label>Breed</Form.Label>
            <Form.Control
              type="text"
              placeholder="Enter breed"
              value={breed}
              onChange={(e) => {
                setBreed(e.target.value);
                handleFilterChange();
              }}
            />
          </Form.Group>
        </Col>
        <Col md={3}>
          <Form.Group controlId="filterAge">
            <Form.Label>Age</Form.Label>
            <Form.Control
              type="number"
              placeholder="Enter age"
              value={age === null ? '' : age}
              onChange={(e) => {
                setAge(e.target.value === '' ? null : parseInt(e.target.value));
                handleFilterChange();
              }}
            />
          </Form.Group>
        </Col>
        <Col md={3}>
          <Form.Group controlId="filterStatus">
            <Form.Label>Status</Form.Label>
            <Form.Control
              type="text"
              placeholder="Enter status"
              value={status}
              onChange={(e) => {
                setStatus(e.target.value);
                handleFilterChange();
              }}
            />
          </Form.Group>
        </Col>
      </Row>
      <Row className="mt-3">
        <Col>
          <Button variant="primary" onClick={handleClearFilters}>
            Clear Filters
          </Button>
        </Col>
      </Row>
    </Form>
  );
};

export default PetFilter;