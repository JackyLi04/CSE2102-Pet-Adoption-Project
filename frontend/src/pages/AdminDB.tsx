import React, { useState } from 'react';
import { Row, Col, Card } from 'react-bootstrap';
import QueryForm from '../components/QueryForm';
import ResponseDisplay from '../components/ReponseDisplay';
import ErrorDisplay from '../components/ErrorDisplay';

const AdminDB: React.FC = () => {
  const [responseData, setResponseData] = useState(null);
  const [error, setError] = useState<string | null>(null);

  const handleQuerySubmit = async (query: string) => {
    try {
      const parsedQuery = JSON.parse(query);
      const response = await fetch('/api/db_query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(parsedQuery),
      });

      if (!response.ok) {
        throw new Error('Error querying the database');
      }

      const result = await response.json();
      setResponseData(result);
      setError(null);
    } catch (err: unknown) {
      if (err instanceof Error) {
        setError(err.message);  // Safe to access `message` property
      } else {
        setError('An unknown error occurred');  // Handle other types of errors
      }
      setResponseData(null);
    }
  };

  return (
    <div className="container mt-4">
      <h2 className="text-center mb-4">Admin DB Query</h2>
      <Row className="justify-content-center">
        <Col className ="d-flex justify-content-center">
          <Card>
            <Card.Body>
              <QueryForm onSubmit={handleQuerySubmit} />
            </Card.Body>
          </Card>
        </Col>
        <Col md={6} className="d-flex justify-content-center">
          {error && <ErrorDisplay error={error} />}
          {responseData && <ResponseDisplay responseData={responseData} />}
        </Col>
      </Row>
    </div>
  );
};

export default AdminDB;
