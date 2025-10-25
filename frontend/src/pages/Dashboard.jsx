import { useEffect, useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import Navigation from '../components/Navigation';
import './Dashboard.css';

function Dashboard() {
  const [userName, setUserName] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    const user = JSON.parse(localStorage.getItem('user') || '{}');
    if (!user.name) {
      navigate('/signup');
    } else {
      setUserName(user.name);
    }
  }, [navigate]);

  const subjects = [
    {
      name: 'Algebra',
      path: '/algebra',
      icon: '📐',
      color: '#667eea',
      description: 'Master linear and quadratic equations',
      units: ['Algebra 1', 'Algebra 2']
    },
    {
      name: 'Trigonometry',
      path: '/trigonometry',
      icon: '📊',
      color: '#48bb78',
      description: 'Explore trigonometric functions and identities',
      units: ['Ratios & Triangles', 'Identities', 'Graphs']
    },
    {
      name: 'Calculus',
      path: '/calculus',
      icon: '∫',
      color: '#ed8936',
      description: 'Learn limits, derivatives, and their applications',
      units: ['Limits', 'Derivatives', 'Applications']
    }
  ];

  return (
    <>
      <Navigation />
      <div className="dashboard-page">
        <div className="container">
          <div className="dashboard-header">
            <h1>Welcome back, {userName}! 👋</h1>
            <p>Choose a subject to start learning or continue where you left off</p>
          </div>

          <div className="subjects-grid-dashboard">
            {subjects.map((subject) => (
              <Link 
                key={subject.name} 
                to={subject.path} 
                className="subject-card-dashboard"
                style={{ borderTopColor: subject.color }}
              >
                <div className="subject-icon-large">{subject.icon}</div>
                <h2 style={{ color: subject.color }}>{subject.name}</h2>
                <p className="subject-description">{subject.description}</p>
                <div className="subject-units">
                  <strong>Units covered:</strong>
                  <ul>
                    {subject.units.map((unit, index) => (
                      <li key={index}>{unit}</li>
                    ))}
                  </ul>
                </div>
                <button className="btn btn-primary" style={{ background: subject.color }}>
                  Start Learning
                </button>
              </Link>
            ))}
          </div>

          <div className="progress-link-card">
            <div className="progress-link-content">
              <h3>📈 Track Your Progress</h3>
              <p>View detailed analytics of your learning journey</p>
            </div>
            <Link to="/progress" className="btn btn-secondary">
              View Progress
            </Link>
          </div>
        </div>
      </div>
    </>
  );
}

export default Dashboard;

