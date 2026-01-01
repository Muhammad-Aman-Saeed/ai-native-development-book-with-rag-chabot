import React, { useState, useEffect } from 'react';
import LoadingSpinner from './LoadingSpinner';

const HardwareRequirements = () => {
  const [hardwareData, setHardwareData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // In a real implementation, we would fetch from the backend API
    // For now, we'll simulate with sample data
    const fetchHardwareData = async () => {
      try {
        // Simulate API call
        await new Promise(resolve => setTimeout(resolve, 800));
        
        // Sample hardware data
        const sampleData = {
          components: [
            {
              id: 'comp-1',
              name: 'NVIDIA Jetson Orin Nano',
              category: 'Processor',
              description: 'AI edge computing module ideal for robotics applications',
              price_usd: 350,
              recommended: true,
              alternatives: ['Raspberry Pi 5', 'Google Coral Dev Board'],
              compatibility: { 'Robot Platform': 'Universal', 'Power': '80W' },
              source_url: 'https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/'
            },
            {
              id: 'comp-2',
              name: 'TurtleBot 4',
              category: 'Robot Platform',
              description: 'ROS 2 compatible robot platform for education and research',
              price_usd: 2200,
              recommended: true,
              alternatives: ['Create custom platform'],
              compatibility: { 'ROS Version': 'ROS 2 Humble Hawksbill', 'Sensors': 'Integrated' },
              source_url: 'https://clearpathrobotics.com/turtlebot-4/'
            },
            {
              id: 'comp-3',
              name: 'Intel RealSense D455',
              category: 'Sensor',
              description: 'Stereo camera for depth perception',
              price_usd: 350,
              recommended: true,
              alternatives: ['StereoLabs ZED2i', 'Intel RealSense D435'],
              compatibility: { 'Interface': 'USB 3.0', 'FOV': '85° H x 58° V' },
              source_url: 'https://www.intelrealsense.com/depth-camera-d455/'
            }
          ]
        };
        
        setHardwareData(sampleData);
        setLoading(false);
      } catch (err) {
        setError('Failed to load hardware requirements');
        setLoading(false);
      }
    };

    fetchHardwareData();
  }, []);

  if (loading) {
    return <LoadingSpinner message="Loading hardware requirements..." />;
  }

  if (error) {
    return <div className="error-message">Error: {error}</div>;
  }

  return (
    <div className="hardware-requirements">
      <h1>Hardware Requirements</h1>
      <p>Updated as of December 2025</p>
      
      {hardwareData && hardwareData.components.map((component) => (
        <div key={component.id} className="hardware-card">
          <div className="card-header">
            <h3>{component.name}</h3>
            <span className={`price ${component.recommended ? 'recommended' : ''}`}>
              ${component.price_usd}
              {component.recommended && <span className="recommended-badge">Recommended</span>}
            </span>
          </div>
          <div className="card-body">
            <p><strong>Category:</strong> {component.category}</p>
            <p><strong>Description:</strong> {component.description}</p>
            {component.compatibility && Object.keys(component.compatibility).length > 0 && (
              <div className="compatibility">
                <strong>Compatibility:</strong>
                <ul>
                  {Object.entries(component.compatibility).map(([key, value]) => (
                    <li key={key}>{key}: {value}</li>
                  ))}
                </ul>
              </div>
            )}
            {component.alternatives && component.alternatives.length > 0 && (
              <div className="alternatives">
                <strong>Alternatives:</strong>
                <ul>
                  {component.alternatives.map((alt, idx) => (
                    <li key={idx}>{alt}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
          {component.source_url && (
            <div className="card-footer">
              <a href={component.source_url} target="_blank" rel="noopener noreferrer">
                View Product Details
              </a>
            </div>
          )}
        </div>
      ))}
      
      <div className="budget-breakdown">
        <h2>Budget Breakdown</h2>
        <div className="budget-options">
          <div className="budget-card">
            <h3>Basic Setup</h3>
            <p>~$1,100</p>
            <ul>
              <li>Raspberry Pi 5</li>
              <li>Custom robot platform</li>
              <li>Basic sensors</li>
            </ul>
          </div>
          <div className="budget-card">
            <h3>Advanced Setup</h3>
            <p>~$5,550</p>
            <ul>
              <li>NVIDIA Jetson Orin Nano</li>
              <li>TurtleBot 4</li>
              <li>Advanced sensors</li>
              <li>Development workstation</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default HardwareRequirements;