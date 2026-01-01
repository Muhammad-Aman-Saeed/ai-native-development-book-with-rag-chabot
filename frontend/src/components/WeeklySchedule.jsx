import React, { useState, useEffect } from 'react';
import LoadingSpinner from './LoadingSpinner';

const WeeklySchedule = ({ moduleId }) => {
  const [scheduleData, setScheduleData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // In a real implementation, we would fetch from the backend API
    // For now, we'll simulate with sample data
    const fetchScheduleData = async () => {
      try {
        // Simulate API call
        await new Promise(resolve => setTimeout(resolve, 800));
        
        // Sample schedule data
        const sampleData = {
          module: 'Module 1: The Robotic Nervous System (ROS 2)',
          weeks: [
            {
              id: 'week-1',
              week_number: 1,
              title: 'Introduction to ROS 2',
              topics: [
                'What is ROS 2?',
                'ROS 2 architecture overview',
                'Installation and setup',
                'Basic concepts: nodes, packages, topics'
              ],
              readings: [
                'Chapter 1: Introduction to ROS 2',
                'Chapter 2: ROS 2 Concepts'
              ],
              assignments: [
                'Install ROS 2 on your development machine',
                'Complete the "Hello World" publisher/subscriber tutorial'
              ],
              learning_objectives: [
                'Understand the purpose and architecture of ROS 2',
                'Install and configure ROS 2 on your system',
                'Create a simple publisher and subscriber'
              ],
              estimated_effort: '8-10 hours'
            },
            {
              id: 'week-2',
              week_number: 2,
              title: 'Nodes and Packages',
              topics: [
                'Creating and managing ROS 2 packages',
                'Node creation and lifecycle',
                'Parameters and configuration'
              ],
              readings: [
                'Chapter 3: ROS 2 Nodes',
                'Chapter 4: Package Management'
              ],
              assignments: [
                'Create a custom ROS 2 package',
                'Implement a node with parameters'
              ],
              learning_objectives: [
                'Create and structure ROS 2 packages',
                'Develop nodes with proper lifecycle management',
                'Use parameters for node configuration'
              ],
              estimated_effort: '8-10 hours'
            }
          ]
        };
        
        setScheduleData(sampleData);
        setLoading(false);
      } catch (err) {
        setError('Failed to load weekly schedule');
        setLoading(false);
      }
    };

    fetchScheduleData();
  }, [moduleId]);

  if (loading) {
    return <LoadingSpinner message="Loading weekly schedule..." />;
  }

  if (error) {
    return <div className="error-message">Error: {error}</div>;
  }

  return (
    <div className="weekly-schedule">
      <h1>{scheduleData.module} - Weekly Schedule</h1>
      <p>Course Duration: 16 Weeks</p>
      
      {scheduleData.weeks.map((week) => (
        <div key={week.id} className="week-card">
          <div className="week-header">
            <h2>Week {week.week_number}: {week.title}</h2>
            <span className="estimated-effort">{week.estimated_effort}</span>
          </div>
          
          <div className="week-content">
            <div className="section">
              <h3>Topics</h3>
              <ul>
                {week.topics.map((topic, idx) => (
                  <li key={idx}>{topic}</li>
                ))}
              </ul>
            </div>
            
            <div className="section">
              <h3>Readings</h3>
              <ul>
                {week.readings.map((reading, idx) => (
                  <li key={idx}>{reading}</li>
                ))}
              </ul>
            </div>
            
            <div className="section">
              <h3>Assignments</h3>
              <ul>
                {week.assignments.map((assignment, idx) => (
                  <li key={idx}>{assignment}</li>
                ))}
              </ul>
            </div>
            
            <div className="section">
              <h3>Learning Objectives</h3>
              <ul>
                {week.learning_objectives.map((objective, idx) => (
                  <li key={idx}>{objective}</li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

export default WeeklySchedule;