import React, { useEffect, useState } from 'react';
import './UserProfile.css';

interface UserProfileData {
  user_id: number;
  username: string;
  data?: string; 
}

const UserProfile: React.FC = () => {
  const [userProfile, setUserProfile] = useState<UserProfileData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchUserProfile = async () => {
      try {
        const response = await fetch('/api/read_users', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            username: 'sampleUser',
          }),
        });

        if (!response.ok) {
          throw new Error('Failed to fetch user profile');
        }

        const data = await response.json();
        setUserProfile(data[0]);
      } catch (error) {
        setError(error.message);
      } finally {
        setLoading(false);
      }
    };

    fetchUserProfile();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="user-profile">
      <h2>User Profile</h2>
      {userProfile ? (
        <div className="profile-details">
          <p><strong>Username:</strong> {userProfile.username}</p>
          <p><strong>User ID:</strong> {userProfile.user_id}</p>
          <p><strong>Additional Data:</strong> {userProfile.data}</p>
        </div>
      ) : (
        <p>No profile data available</p>
      )}
    </div>
  );
};

export default UserProfile;
