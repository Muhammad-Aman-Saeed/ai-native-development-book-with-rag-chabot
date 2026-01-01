import React from 'react';
import './LoadingSpinner.css';

const LoadingSpinner = ({ message = "Loading..." }) => {
  return (
    <div className="loading-container" role="status" aria-live="polite">
      <div className="loading-spinner">
        <div className="spinner-circle spinner-inner"></div>
        <div className="spinner-circle spinner-outer"></div>
      </div>
      <p className="loading-message">{message}</p>
    </div>
  );
};

export default LoadingSpinner;