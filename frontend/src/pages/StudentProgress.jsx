import { useState, useEffect } from 'react';
import ProgressChart from '../components/ProgressChart';
import './StudentProgress.css';

function StudentProgress() {
  const [progressData, setProgressData] = useState(null);
  const [userName, setUserName] = useState('');

  useEffect(() => {
    const user = JSON.parse(localStorage.getItem('user') || '{}');
    setUserName(user.name || 'Student');

    const progress = JSON.parse(localStorage.getItem('progress') || '{}');
    setProgressData(progress);
  }, []);

  if (!progressData) {
    return <div className="spinner"></div>;
  }

  const calculateSuccessRate = (subject) => {
    const total = subject.correct + subject.incorrect;
    if (total === 0) return 0;
    return ((subject.correct / total) * 100).toFixed(1);
  };

  const totalSolved = Object.values(progressData).reduce((sum, s) => sum + s.solved, 0);
  const totalCorrect = Object.values(progressData).reduce((sum, s) => sum + s.correct, 0);
  const totalIncorrect = Object.values(progressData).reduce((sum, s) => sum + s.incorrect, 0);
  const totalChecked = Object.values(progressData).reduce((sum, s) => sum + s.checkedAnswer, 0);
  const overallSuccessRate = totalCorrect + totalIncorrect > 0 
    ? ((totalCorrect / (totalCorrect + totalIncorrect)) * 100).toFixed(1)
    : 0;

  return (
    <div className="progress-page">
      <div className="container">
        <h1 className="progress-title">📈 Your Progress Dashboard</h1>
        <p className="progress-subtitle">Track your learning journey, {userName}!</p>

        <div className="overall-stats">
          <div className="stat-card total">
            <div className="stat-icon">📚</div>
            <div className="stat-value">{totalSolved}</div>
            <div className="stat-label">Total Problems Solved</div>
          </div>
          <div className="stat-card correct">
            <div className="stat-icon">✓</div>
            <div className="stat-value">{totalCorrect}</div>
            <div className="stat-label">Correct Answers</div>
          </div>
          <div className="stat-card incorrect">
            <div className="stat-icon">✗</div>
            <div className="stat-value">{totalIncorrect}</div>
            <div className="stat-label">Incorrect Answers</div>
          </div>
          <div className="stat-card checked">
            <div className="stat-icon">👁</div>
            <div className="stat-value">{totalChecked}</div>
            <div className="stat-label">Answers Checked</div>
          </div>
          <div className="stat-card rate">
            <div className="stat-icon">🎯</div>
            <div className="stat-value">{overallSuccessRate}%</div>
            <div className="stat-label">Success Rate</div>
          </div>
        </div>

        <ProgressChart progressData={progressData} />

        <div className="subject-breakdown">
          <h2>Subject Breakdown</h2>
          <div className="subjects-list">
            {Object.keys(progressData).map((subject) => {
              const subjectData = progressData[subject];
              const successRate = calculateSuccessRate(subjectData);
              
              return (
                <div key={subject} className={`subject-progress-card ${subject}`}>
                  <div className="subject-header">
                    <h3>
                      {subject === 'algebra' && '📐'} 
                      {subject === 'trigonometry' && '📊'} 
                      {subject === 'calculus' && '∫'} 
                      {' '}
                      {subject.charAt(0).toUpperCase() + subject.slice(1)}
                    </h3>
                    <div className="subject-success-rate">{successRate}% Success</div>
                  </div>
                  
                  <div className="subject-stats-grid">
                    <div className="subject-stat">
                      <div className="subject-stat-value">{subjectData.solved}</div>
                      <div className="subject-stat-label">Total Solved</div>
                    </div>
                    <div className="subject-stat">
                      <div className="subject-stat-value correct-text">{subjectData.correct}</div>
                      <div className="subject-stat-label">Correct</div>
                    </div>
                    <div className="subject-stat">
                      <div className="subject-stat-value incorrect-text">{subjectData.incorrect}</div>
                      <div className="subject-stat-label">Incorrect</div>
                    </div>
                    <div className="subject-stat">
                      <div className="subject-stat-value checked-text">{subjectData.checkedAnswer}</div>
                      <div className="subject-stat-label">Checked</div>
                    </div>
                  </div>

                  <div className="progress-bar">
                    <div 
                      className="progress-bar-fill correct-bg" 
                      style={{ 
                        width: `${subjectData.solved > 0 ? (subjectData.correct / subjectData.solved) * 100 : 0}%` 
                      }}
                    ></div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {totalSolved === 0 && (
          <div className="no-progress-message">
            <h3>No progress yet!</h3>
            <p>Start solving problems to see your progress here.</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default StudentProgress;

