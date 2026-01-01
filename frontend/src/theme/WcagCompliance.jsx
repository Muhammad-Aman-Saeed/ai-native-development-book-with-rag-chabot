import React from 'react';

// A component that adds WCAG compliance features to the site
const WcagCompliance = () => {
  return (
    <div className="wcag-compliance" style={{ display: 'none' }}>
      {/* Skip to main content link for keyboard users */}
      <a href="#main" className="skip-to-content">
        Skip to main content
      </a>
      
      {/* Focus indicator styles */}
      <style jsx>{`
        .skip-to-content {
          position: absolute;
          top: -40px;
          left: 6px;
          background: var(--ifm-color-primary);
          color: white;
          padding: 8px;
          text-decoration: none;
          border-radius: 4px;
          z-index: 1000;
        }
        
        .skip-to-content:focus {
          top: 6px;
        }
        
        /* Ensure focus indicators are visible */
        *:focus {
          outline: 2px solid var(--ifm-color-primary);
          outline-offset: 2px;
        }
        
        /* High contrast mode support */
        @media (prefers-contrast: high) {
          * {
            border-color: CanvasText !important;
          }
          
          img {
            opacity: 0.8;
          }
        }
        
        /* Reduced motion support */
        @media (prefers-reduced-motion: reduce) {
          * {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
          }
        }
      `}</style>
    </div>
  );
};

export default WcagCompliance;