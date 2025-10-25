import { Link } from 'react-router-dom';
import { useState, useEffect } from 'react';
import './Navigation.css';

function Navigation() {
  const [userName, setUserName] = useState('');

  useEffect(() => {
    const user = JSON.parse(localStorage.getItem('user') || '{}');
    setUserName(user.name || 'Student');
  }, []);

  return (
    <nav className="navigation">
      <div className="container nav-container">
        <div className="nav-brand">
          <h2>Math Lessons</h2>
        </div>
        <div className="nav-links">
          <Link to="/dashboard" className="nav-link">Dashboard</Link>
          <Link to="/algebra" className="nav-link">Algebra</Link>
          <Link to="/trigonometry" className="nav-link">Trigonometry</Link>
          <Link to="/calculus" className="nav-link">Calculus</Link>
          <Link to="/progress" className="nav-link">Progress</Link>
        </div>
        <div className="nav-user">
          <span>Welcome, {userName}</span>
        </div>
      </div>
    </nav>
  );
}

export default Navigation;

