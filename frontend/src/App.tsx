import { BrowserRouter as Router, Route, Routes } from 'react-router-dom'
import './App.css'

import AdminDB from './pages/AdminDB';
import PetList from './pages/PetList';
import NavBar from './components/NavBar'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/admin/db" element={<AdminDB />} />
        <Route path = "/pets" element={<PetList />} />
      </Routes>
    </Router>
  );
}

export default App
