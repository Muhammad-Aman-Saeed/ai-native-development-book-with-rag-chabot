import React, {useEffect} from 'react';

// Component to hide table of contents on home page
const HideTOC = () => {
  useEffect(() => {
    // Check if we're on the home page
    const isHomePage = window.location.pathname === '/' || window.location.pathname === '/index.html';
    
    if (isHomePage) {
      // Hide table of contents by adding CSS
      const style = document.createElement('style');
      style.innerHTML = `
        .col--3.table-of-contents {
          display: none !important;
        }
        .col--3.table-of-contents + .col--9 {
          flex: 0 0 100%;
          max-width: 100%;
        }
      `;
      document.head.appendChild(style);
      
      // Cleanup function
      return () => {
        document.head.removeChild(style);
      };
    }
  }, []);

  return null;
};

export default HideTOC;