import React from 'react';
import './PageLoadingSpinner.css';

const PageLoadingSpinner = () => {
  return (
    <div className="loading-spinner-overlay">
      <div className="loading-spinner">
        <div className="spinner-icon">
          <svg 
            className="spinner-svg" 
            viewBox="0 0 50 50"
          >
            <circle
              className="spinner-path"
              cx="25"
              cy="25"
              r="20"
              fill="none"
              strokeWidth="4"
            />
          </svg>
        </div>
        <div className="loading-text">Loading content...</div>
      </div>
    </div>
  );
};

export default PageLoadingSpinner;