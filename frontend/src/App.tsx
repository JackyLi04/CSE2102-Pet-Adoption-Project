import { BrowserRouter as Router, Route, Routes } from 'react-router-dom'
import './App.css'

import AdminDB from './pages/AdminDB';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/admin/db" element={<AdminDB />} />
      </Routes>
    </Router>
  );
}

export default App
