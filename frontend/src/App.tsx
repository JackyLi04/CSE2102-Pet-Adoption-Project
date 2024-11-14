import { BrowserRouter as Router, Route, Routes } from 'react-router-dom'
import './App.css'

import AdminDB from './pages/AdminDB';
import PetList from './pages/PetList';
import NavBar from './components/NavBar'

function App() {
  return (
    <Router>
      <NavBar />
      <Routes>
        <Route path="/" element={<h2>Welcome to Home</h2>} />
        <Route path="/admin/db" element={<AdminDB />} />
        <Route path="/pets" element={<PetList />} />
        <Route path="/contact" element={<h2>Contact Us</h2>} />
        <Route path="/profile" element={<h2>Profile Page</h2>} />
        <Route path="/signin" element={<h2>Sign In / Sign Up</h2>} />
      </Routes>
    </Router>
  );
}

export default App
