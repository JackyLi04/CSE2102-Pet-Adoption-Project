import { BrowserRouter as Router, Route, Routes } from 'react-router-dom'
import './App.css'

import AdminDB from './pages/AdminDB';
import PetList from './pages/PetList';
import Login from './pages/Login';
import Scheduler from './pages/Scheduler';
import NavBar from './components/NavBar'

function App() {
  return (
    <Router>
      <NavBar />
      <Routes>
        <Route path="/" element={<h2>Home</h2>} />
        <Route path="/admin/db" element={<AdminDB />} />
        <Route path="/pets" element={<PetList />} />
        <Route path="/appointments" element={<Scheduler />} />
        <Route path="/contact" element={<h2>Contact Us</h2>} />
        <Route path="/profile" element={<h2>Profile Page</h2>} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </Router>
  );
}

export default App
