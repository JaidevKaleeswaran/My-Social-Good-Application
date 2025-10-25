import { useState } from 'react';
import axios from 'axios';
import './PracticeProblem.css';

function PracticeProblem({ problem, onComplete, subject, unitId }) {
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [showResult, setShowResult] = useState(false);
  const [result, setResult] = useState(null);
  const [checkedAnswer, setCheckedAnswer] = useState(false);

  const handleCheckAnswer = async () => {
    if (selectedAnswer === null) {
      alert('Please select an answer first');
      return;
    }

    try {
      const response = await axios.post('http://localhost:8000/api/validate', {
        problem_id: problem.id,
        selected_answer: selectedAnswer
      });

      setResult(response.data);
      setShowResult(true);
      setCheckedAnswer(true);

      // Save progress
      onComplete({
        problemId: problem.id,
        subject,
        unitId,
        correct: response.data.correct,
        checkedBeforeSubmit: false
      });
    } catch (error) {
      console.error('Error validating answer:', error);
      alert('Error checking answer. Please try again.');
    }
  };

  const handleShowAnswer = async () => {
    try {
      const response = await axios.post('http://localhost:8000/api/validate', {
        problem_id: problem.id,
        selected_answer: selectedAnswer !== null ? selectedAnswer : 0
      });

      setResult(response.data);
      setShowResult(true);
      setCheckedAnswer(true);

      // Mark as checked before submit
      onComplete({
        problemId: problem.id,
        subject,
        unitId,
        correct: false,
        checkedBeforeSubmit: true
      });
    } catch (error) {
      console.error('Error fetching answer:', error);
      alert('Error fetching answer. Please try again.');
    }
  };

  const handleNext = () => {
    setSelectedAnswer(null);
    setShowResult(false);
    setResult(null);
    setCheckedAnswer(false);
  };

  return (
    <div className="practice-problem">
      <h3 className="problem-question">{problem.question}</h3>
      <div className="choices-container">
        {problem.choices.map((choice, index) => (
          <div
            key={index}
            className={`
              radio-option 
              ${selectedAnswer === index ? 'selected' : ''}
              ${showResult && result.correct_answer === index ? 'correct' : ''}
              ${showResult && selectedAnswer === index && !result.correct ? 'incorrect' : ''}
            `}
            onClick={() => !showResult && setSelectedAnswer(index)}
          >
            <input
              type="radio"
              name={`problem-${problem.id}`}
              checked={selectedAnswer === index}
              onChange={() => setSelectedAnswer(index)}
              disabled={showResult}
            />
            <label>{choice}</label>
          </div>
        ))}
      </div>

      {!showResult && (
        <div className="problem-actions">
          <button onClick={handleCheckAnswer} className="btn btn-primary">
            Submit Answer
          </button>
          <button onClick={handleShowAnswer} className="btn btn-secondary">
            Check Answer
          </button>
        </div>
      )}

      {showResult && (
        <div className={`result-container ${result.correct ? 'result-correct' : 'result-incorrect'}`}>
          <div className="result-header">
            {result.correct ? (
              <span className="result-icon">✓</span>
            ) : (
              <span className="result-icon">✗</span>
            )}
            <h4>{result.correct ? 'Correct!' : 'Incorrect'}</h4>
          </div>
          <div className="result-explanation">
            <p><strong>Explanation:</strong></p>
            <p>{result.explanation}</p>
          </div>
          <button onClick={handleNext} className="btn btn-primary">
            Next Problem
          </button>
        </div>
      )}
    </div>
  );
}

export default PracticeProblem;

