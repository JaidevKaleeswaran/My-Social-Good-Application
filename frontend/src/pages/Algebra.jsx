import { useState, useEffect } from 'react';
import axios from 'axios';
import LessonContent from '../components/LessonContent';
import PracticeProblem from '../components/PracticeProblem';
import StudyTips from '../components/StudyTips';
import ChatBot from '../components/ChatBot';
import './SubjectPage.css';

function Algebra() {
  const [lessons, setLessons] = useState(null);
  const [problems, setProblems] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedUnit, setSelectedUnit] = useState(0);
  const [currentProblemIndex, setCurrentProblemIndex] = useState(0);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [lessonsRes, problemsRes] = await Promise.all([
          axios.get('http://localhost:8000/api/lessons/algebra'),
          axios.get('http://localhost:8000/api/problems/algebra')
        ]);
        setLessons(lessonsRes.data);
        setProblems(problemsRes.data);
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  const handleProblemComplete = (progressData) => {
    // Get existing progress
    const progress = JSON.parse(localStorage.getItem('progress') || '{}');
    const subject = 'algebra';
    
    if (!progress[subject]) {
      progress[subject] = { solved: 0, correct: 0, incorrect: 0, checkedAnswer: 0, problems: {} };
    }

    // Check if this problem was already solved
    const problemKey = progressData.problemId;
    if (!progress[subject].problems[problemKey]) {
      progress[subject].problems[problemKey] = true;
      progress[subject].solved++;
      
      if (progressData.checkedBeforeSubmit) {
        progress[subject].checkedAnswer++;
      } else if (progressData.correct) {
        progress[subject].correct++;
      } else {
        progress[subject].incorrect++;
      }
      
      localStorage.setItem('progress', JSON.stringify(progress));
    }

    // Move to next problem
    if (lessons && problems) {
      const unitId = lessons.units[selectedUnit].id;
      const unitProblems = problems[unitId];
      
      if (currentProblemIndex < unitProblems.length - 1) {
        setCurrentProblemIndex(currentProblemIndex + 1);
      }
    }
  };

  if (loading) {
    return <div className="spinner"></div>;
  }

  if (!lessons || !problems) {
    return <div className="error-container">Failed to load content. Please refresh the page.</div>;
  }

  const currentUnit = lessons.units[selectedUnit];
  const unitProblems = problems[currentUnit.id];
  const currentProblem = unitProblems[currentProblemIndex];

  return (
    <div className="subject-page">
      <ChatBot subject="algebra" unitId={currentUnit.id} />
      <div className="container">
        <h1 className="subject-title algebra-theme">📐 Algebra</h1>
        
        <StudyTips subject="algebra" />
        
        <div className="unit-selector">
          {lessons.units.map((unit, index) => (
            <button
              key={unit.id}
              className={`unit-button ${selectedUnit === index ? 'active' : ''}`}
              onClick={() => {
                setSelectedUnit(index);
                setCurrentProblemIndex(0);
              }}
            >
              {unit.name}
            </button>
          ))}
        </div>

        <LessonContent unit={currentUnit} />

        <div className="practice-section">
          <h2 className="practice-title">Practice Problems</h2>
          <div className="problem-counter">
            Problem {currentProblemIndex + 1} of {unitProblems.length}
          </div>
          
          {currentProblem && (
            <PracticeProblem
              problem={currentProblem}
              onComplete={handleProblemComplete}
              subject="algebra"
              unitId={currentUnit.id}
            />
          )}

          {currentProblemIndex === unitProblems.length - 1 && (
            <div className="unit-complete-message">
              <p>🎉 Great job! You've completed all problems in this unit.</p>
              {selectedUnit < lessons.units.length - 1 && (
                <button
                  className="btn btn-primary"
                  onClick={() => {
                    setSelectedUnit(selectedUnit + 1);
                    setCurrentProblemIndex(0);
                  }}
                >
                  Next Unit
                </button>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default Algebra;

