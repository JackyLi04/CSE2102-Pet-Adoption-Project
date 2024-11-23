import React, { useState } from 'react';
import { Container } from 'react-bootstrap';
import LoginForm from '../components/LoginForm';

const Login: React.FC = () => {
  const [error, setError] = useState<string | null>(null);

  const handleLogin = async (email: string, password: string) => {
    setError(null);

    try {
      const response = await fetch('/api/read_users', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password }),
      });

      if (response.status === 200) {
        const data = await response.json();
        console.log('Login successful:', data);
        alert('Login successful');
      } else {
        const errorData = await response.json();
        setError(errorData.error || 'Invalid credentials');
      }
    } catch (err) {
      console.error('Error logging in:', err);
      setError('An unexpected error occurred');
    }
  };

  return (
    <Container className="mt-5" style={{ maxWidth: '400px' }}>
      <h2>Login</h2>
      <LoginForm onLogin={handleLogin} error={error} />
    </Container>
  );
};

export default Login;

