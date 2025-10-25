import { useState, useEffect } from 'react';
import axios from 'axios';
import './StudyTips.css';

function StudyTips({ subject }) {
  const [tips, setTips] = useState([]);
  const [loading, setLoading] = useState(true);
  const [currentTip, setCurrentTip] = useState(0);
  const [showTips, setShowTips] = useState(false);

  useEffect(() => {
    const fetchTips = async () => {
      try {
        const response = await axios.get(`http://localhost:8000/api/study-tips/${subject}`);
        setTips(response.data.tips);
      } catch (error) {
        console.error('Error fetching study tips:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchTips();
  }, [subject]);

  if (loading || tips.length === 0) {
    return null;
  }

  const nextTip = () => {
    setCurrentTip((prev) => (prev + 1) % tips.length);
  };

  const prevTip = () => {
    setCurrentTip((prev) => (prev - 1 + tips.length) % tips.length);
  };

  return (
    <div className="study-tips-container">
      <button 
        className="study-tips-toggle"
        onClick={() => setShowTips(!showTips)}
      >
        {showTips ? '🔽' : '🤖'} AI Study Tips {showTips ? '(Hide)' : '(Show)'}
      </button>

      {showTips && (
        <div className="study-tips-card">
          <div className="study-tips-header">
            <span className="tip-icon">{tips[currentTip].icon}</span>
            <h3>{tips[currentTip].title}</h3>
          </div>
          <p className="tip-content">{tips[currentTip].tip}</p>
          <div className="tip-navigation">
            <button onClick={prevTip} className="tip-nav-btn">← Previous</button>
            <span className="tip-counter">{currentTip + 1} of {tips.length}</span>
            <button onClick={nextTip} className="tip-nav-btn">Next →</button>
          </div>
          <div className="ai-badge">
            <span className="ai-icon">✨</span> AI-Powered Learning Tips
          </div>
        </div>
      )}
    </div>
  );
}

export default StudyTips;


