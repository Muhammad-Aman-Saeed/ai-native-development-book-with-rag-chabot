import React from 'react';

const AccessibilityWrapper = ({ children }) => {
  return (
    <div 
      className="accessibility-wrapper"
      role="main"
      tabIndex="-1"
      style={{ outline: 'none' }}
    >
      {children}
    </div>
  );
};

export default AccessibilityWrapper;