import React, { useState, useEffect } from 'react';
import { Form, Row, Col, Button } from 'react-bootstrap';

interface PetFilterProps {
  onFilterApply: (filters: {
    species: string;
    breed: string;
    age: number | null;
    status: string;
  }) => void;
}

const PetFilter: React.FC<PetFilterProps> = ({ onFilterApply }) => {
  const [speciesOptions, setSpeciesOptions] = useState<string[]>([]);
  const [breedOptions, setBreedOptions] = useState<string[]>([]);
  const [statusOptions, setStatusOptions] = useState<string[]>([]);

  const [species, setSpecies] = useState<string>('');
  const [breed, setBreed] = useState<string>('');
  const [age, setAge] = useState<number | null>(null);
  const [status, setStatus] = useState<string>('');

  // Fetch species and status options on component mount
  useEffect(() => {
    const fetchFilterOptions = async () => {
      try {
        const response = await fetch('/api/read_pets/options'); // Adjust endpoint as needed
        if (!response.ok) {
          throw new Error('Failed to fetch filter options');
        }
        const data = await response.json();
        setSpeciesOptions(data.species || []);
        setStatusOptions(data.statuses || []);
      } catch (error) {
        console.error(error);
      }
    };

    fetchFilterOptions();
  }, []);

  // Fetch breeds whenever species is selected
  useEffect(() => {
    const fetchBreeds = async () => {
      if (!species) {
        setBreedOptions([]); // Clear breed options if no species is selected
        setBreed(''); // Clear breed filter value
        return;
      }

      try {
        const response = await fetch(`/api/read_pets/breeds?species=${species}`);
        if (!response.ok) {
          throw new Error('Failed to fetch breeds');
        }
        const data = await response.json();
        setBreedOptions(data.breeds || []);
        setBreed(''); // Reset breed selection when species changes
      } catch (error) {
        console.error(error);
        setBreedOptions([]);
      }
    };

    fetchBreeds();
  }, [species]);

  const handleApplyFilters = () => {
    // Trigger the parent component's filter function
    onFilterApply({ species, breed, age, status });
  };

  const handleClearFilters = () => {
    setSpecies('');
    setBreed('');
    setAge(null);
    setStatus('');
    setBreedOptions([]); // Clear breed options
    onFilterApply({ species: '', breed: '', age: null, status: '' });
  };

  return (
    <Form className="mb-4">
      <Row>
        <Col md={3}>
          <Form.Group controlId="filterSpecies">
            <Form.Label>Species</Form.Label>
            <Form.Select
              value={species}
              onChange={(e) => setSpecies(e.target.value)}
            >
              <option value="">All Species</option>
              {speciesOptions.map((option) => (
                <option key={option} value={option}>
                  {option}
                </option>
              ))}
            </Form.Select>
          </Form.Group>
        </Col>
        <Col md={3}>
          <Form.Group controlId="filterBreed">
            <Form.Label>Breed</Form.Label>
            <Form.Select
              value={breed}
              onChange={(e) => setBreed(e.target.value)}
              disabled={!breedOptions.length} // Disable if no breeds are available
            >
              <option value="">All Breeds</option>
              {breedOptions.map((option) => (
                <option key={option} value={option}>
                  {option}
                </option>
              ))}
            </Form.Select>
          </Form.Group>
        </Col>
        <Col md={3}>
          <Form.Group controlId="filterAge">
            <Form.Label>Age</Form.Label>
            <Form.Control
              type="number"
              placeholder="Enter age"
              value={age === null ? '' : age}
              onChange={(e) =>
                setAge(e.target.value === '' ? null : parseInt(e.target.value))
              }
            />
          </Form.Group>
        </Col>
        <Col md={3}>
          <Form.Group controlId="filterStatus">
            <Form.Label>Status</Form.Label>
            <Form.Select
              value={status}
              onChange={(e) => setStatus(e.target.value)}
            >
              <option value="">All Statuses</option>
              {statusOptions.map((option) => (
                <option key={option} value={option}>
                  {option}
                </option>
              ))}
            </Form.Select>
          </Form.Group>
        </Col>
      </Row>
      <Row className="mt-3">
        <Col>
          <Button variant="primary" onClick={handleApplyFilters}>
            Update Search
          </Button>
          <Button variant="secondary" className="ms-2" onClick={handleClearFilters}>
            Clear Filters
          </Button>
        </Col>
      </Row>
    </Form>
  );
};

export default PetFilter;