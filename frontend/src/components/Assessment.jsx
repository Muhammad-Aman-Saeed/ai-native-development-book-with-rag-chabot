import React, { useState, useEffect } from 'react';
import LoadingSpinner from './LoadingSpinner';

const Assessment = ({ assessmentId }) => {
  const [assessment, setAssessment] = useState(null);
  const [answers, setAnswers] = useState({});
  const [loading, setLoading] = useState(true);
  const [submitted, setSubmitted] = useState(false);
  const [score, setScore] = useState(null);

  useEffect(() => {
    // In a real implementation, we would fetch from the backend API
    // For now, we'll simulate with sample data
    const fetchAssessment = async () => {
      try {
        // Simulate API call
        await new Promise(resolve => setTimeout(resolve, 800));
        
        // Sample assessment data
        const sampleAssessment = {
          id: 'assessment-1',
          title: 'Module 1: Introduction to ROS 2 Quiz',
          type: 'quiz',
          difficulty: 'intermediate',
          instructions: 'Answer all questions. Multiple choice questions have only one correct answer.',
          estimated_duration: '30 minutes',
          questions: [
            {
              id: 'q1',
              text: 'What does ROS stand for?',
              type: 'multiple_choice',
              options: ['Robot Operating System', 'Robotic Operational Software', 'Robotics Open Source', 'Robotic Operating Suite'],
              correct_answer: 'Robot Operating System'
            },
            {
              id: 'q2',
              text: 'Which of the following is a core concept in ROS 2?',
              type: 'multiple_choice',
              options: ['Nodes', 'Topics', 'Services', 'All of the above'],
              correct_answer: 'All of the above'
            },
            {
              id: 'q3',
              text: 'Explain the difference between ROS 1 and ROS 2.',
              type: 'short_answer',
              points: 5
            }
          ]
        };
        
        setAssessment(sampleAssessment);
        setLoading(false);
      } catch (err) {
        console.error('Failed to load assessment:', err);
        setLoading(false);
      }
    };

    fetchAssessment();
  }, [assessmentId]);

  const handleAnswerChange = (questionId, value) => {
    setAnswers(prev => ({
      ...prev,
      [questionId]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    // In a real implementation, we would submit to the backend API
    // For now, we'll simulate submission
    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 1000));
      
      // Calculate score (simplified)
      let correct = 0;
      assessment.questions.forEach(q => {
        if (answers[q.id] === q.correct_answer) {
          correct++;
        }
      });
      
      const calculatedScore = Math.round((correct / assessment.questions.length) * 100);
      setScore(calculatedScore);
      setSubmitted(true);
    } catch (err) {
      console.error('Failed to submit assessment:', err);
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading assessment..." />;
  }

  if (!assessment) {
    return <div className="error-message">Assessment not found</div>;
  }

  if (submitted) {
    return (
      <div className="assessment-result">
        <h1>Assessment Complete!</h1>
        <h2>Score: {score}%</h2>
        <p>Thank you for completing the assessment.</p>
        <button onClick={() => { setSubmitted(false); setScore(null); }}>Take Again</button>
      </div>
    );
  }

  return (
    <div className="assessment">
      <h1>{assessment.title}</h1>
      <p><strong>Type:</strong> {assessment.type} | <strong>Difficulty:</strong> {assessment.difficulty}</p>
      <p><strong>Estimated Duration:</strong> {assessment.estimated_duration}</p>
      <p>{assessment.instructions}</p>
      
      <form onSubmit={handleSubmit}>
        {assessment.questions.map((question) => (
          <div key={question.id} className="question">
            <h3>Question {question.id.replace('q', '')}: {question.text}</h3>
            
            {question.type === 'multiple_choice' && (
              <div className="options">
                {question.options.map((option, idx) => (
                  <div key={idx} className="option">
                    <input
                      type="radio"
                      id={`${question.id}-${idx}`}
                      name={question.id}
                      value={option}
                      onChange={(e) => handleAnswerChange(question.id, e.target.value)}
                    />
                    <label htmlFor={`${question.id}-${idx}`}>{option}</label>
                  </div>
                ))}
              </div>
            )}
            
            {question.type === 'short_answer' && (
              <textarea
                value={answers[question.id] || ''}
                onChange={(e) => handleAnswerChange(question.id, e.target.value)}
                placeholder="Type your answer here..."
                rows="4"
                cols="50"
              />
            )}
          </div>
        ))}
        
        <button type="submit" className="submit-btn">Submit Assessment</button>
      </form>
    </div>
  );
};

export default Assessment;