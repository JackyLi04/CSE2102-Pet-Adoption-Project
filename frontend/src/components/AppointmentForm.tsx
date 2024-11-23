import React, { useState, useEffect } from 'react';
import { Form, Button } from 'react-bootstrap';

interface AppointmentFormComponentProps {
  selectedDate?: Date | null;
  onSubmit: (formData: { petId: string; userId: string; visit_date: string; visit_time: string }) => void;
}

const AppointmentFormComponent: React.FC<AppointmentFormComponentProps> = ({
  onSubmit,
  selectedDate,
}) => {
  const [petId, setPetId] = useState('');
  const [userId, setUserId] = useState('');
  const [visitDate, setVisitDate] = useState('');
  const [visitTime, setVisitTime] = useState('');

  useEffect(() => {
    if (selectedDate) {
      const formattedDate = selectedDate.toISOString().split('T')[0]; // Format as YYYY-MM-DD
      setVisitDate(formattedDate);
    }
  }, [selectedDate]);

  // Generate dropdown options for times from 9:00 AM to 5:00 PM in 30-minute increments
  const generateTimeOptions = () => {
    const options = [];
    const startHour = 9;
    const endHour = 17;

    for (let hour = startHour; hour < endHour; hour++) {
      for (let minutes of [0, 30]) {
        const time = new Date();
        time.setHours(hour, minutes, 0, 0);
        options.push(
          time.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit',
            hour12: true,
          })
        );
      }
    }

    return options;
  };

  const timeOptions = generateTimeOptions();

  const handleSubmit = (event: React.FormEvent) => {
    event.preventDefault();
    onSubmit({ petId, userId, visit_date: visitDate, visit_time: visitTime });
  };

  return (
    <Form onSubmit={handleSubmit}>
      <Form.Group controlId="petId" className="mb-3">
        <Form.Label>Pet ID</Form.Label>
        <Form.Control
          type="text"
          placeholder="Enter Pet ID"
          value={petId}
          onChange={(e) => setPetId(e.target.value)}
          required
        />
      </Form.Group>

      <Form.Group controlId="userId" className="mb-3">
        <Form.Label>User ID</Form.Label>
        <Form.Control
          type="text"
          placeholder="Enter User ID"
          value={userId}
          onChange={(e) => setUserId(e.target.value)}
          required
        />
      </Form.Group>

      <Form.Group controlId="visitDate" className="mb-3">
        <Form.Label>Visit Date</Form.Label>
        <Form.Control
          type="date"
          value={visitDate}
          onChange={(e) => setVisitDate(e.target.value)}
          required
        />
      </Form.Group>

      <Form.Group controlId="visitTime" className="mb-3">
        <Form.Label>Visit Time</Form.Label>
        <Form.Select
          value={visitTime}
          onChange={(e) => setVisitTime(e.target.value)}
          required
        >
          <option value="" disabled>
            Select a time
          </option>
          {timeOptions.map((time) => (
            <option key={time} value={time}>
              {time}
            </option>
          ))}
        </Form.Select>
      </Form.Group>

      <Button variant="primary" type="submit">
        Schedule Appointment
      </Button>
    </Form>
  );
};

export default AppointmentFormComponent;
