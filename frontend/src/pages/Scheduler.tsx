import React, { useState } from 'react';
import CalendarComponent from '../components/Calendar';
import AppointmentFormComponent from '../components/AppointmentForm';
import { Container, Row, Col, Alert } from 'react-bootstrap';
import './Appointments.css'; // Import the scoped CSS file

const Scheduler: React.FC = () => {
  const [selectedDate, setSelectedDate] = useState<Date | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  // Handle date selection from the calendar
  const handleDateSelect = (date: Date) => {
    setSelectedDate(date);
  };

  // Handle appointment form submission
  const handleSubmit = async (formData: { petId: string; userId: string; visit_date: string; visit_time: string }) => {
    setMessage(null);
    setError(null);

    try {
      const response = await fetch('/api/create_visit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData),
      });

      if (response.status === 201) {
        setMessage('Visit scheduled successfully!');
      } else {
        const errorData = await response.json();
        setError(errorData.message || 'Failed to schedule visit');
      }
    } catch (err) {
      console.error('Error scheduling visit:', err);
      setError('An unexpected error occurred');
    }
  };

  return (
    <div className="scheduler-page">
      <Container className="appointments-container">
        <Row>
          <Col md={6}>
            <div className="calendar-section">
              <CalendarComponent onDateSelect={handleDateSelect} />
            </div>
          </Col>
          <Col md={6}>
            <div className="appointment-form-section">
              {message && <Alert variant="success">{message}</Alert>}
              {error && <Alert variant="danger">{error}</Alert>}
              <AppointmentFormComponent
                selectedDate={selectedDate}
                onSubmit={handleSubmit}
              />
            </div>
          </Col>
        </Row>
      </Container>
    </div>
  );
};

export default Scheduler;
