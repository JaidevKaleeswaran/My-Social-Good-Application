import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Navigation from './components/Navigation';
import Home from './pages/Home';
import SignUp from './pages/SignUp';
import Dashboard from './pages/Dashboard';
import Algebra from './pages/Algebra';
import Trigonometry from './pages/Trigonometry';
import Calculus from './pages/Calculus';
import StudentProgress from './pages/StudentProgress';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/signup" element={<SignUp />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/algebra" element={<><Navigation /><Algebra /></>} />
        <Route path="/trigonometry" element={<><Navigation /><Trigonometry /></>} />
        <Route path="/calculus" element={<><Navigation /><Calculus /></>} />
        <Route path="/progress" element={<><Navigation /><StudentProgress /></>} />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </Router>
  );
}

export default App;

