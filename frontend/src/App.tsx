import { BrowserRouter as Router, Route, Routes } from 'react-router-dom'
import './App.css'

import AdminDB from './pages/AdminDB';
import PetList from './pages/PetList';
import NavBar from './components/NavBar';
import Home from './pages/Home';
import ContactForm from './pages/ContactForm';
import Login from './pages/Login';
import Scheduler from './pages/Scheduler';
import UserProfile from './pages/UserProfile';

function App() {
  return (
    <Router>
      <NavBar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/admin/db" element={<AdminDB />} />
        <Route path="/pets" element={<PetList />} />
        <Route path="/appointments" element={<Scheduler />} />
        <Route path="/contact" element={<ContactForm />} />
        //<Route path="/profile" element={<h2>Profile Page</h2>} />
        <Route path="/login" element={<Login />} />
        <Route path="/profile" element={<UserProfile />} />
        //<Route path="/signin" element={<h2>Sign In / Sign Up</h2>} />
        <Route path="/user/profile" element={<UserProfile />} />
      </Routes>
    </Router>
  );
}

export default App
