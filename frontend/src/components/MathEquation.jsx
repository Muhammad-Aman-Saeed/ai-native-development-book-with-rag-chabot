import React from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// MathEquation component for rendering LaTeX equations
const MathEquation = ({ children, inline = false }) => {
  return (
    <BrowserOnly>
      {() => {
        const { InlineMath, BlockMath } = require('react-katex');
        require('katex/dist/katex.min.css');

        if (inline) {
          return <InlineMath math={children} />;
        }
        return <BlockMath math={children} />;
      }}
    </BrowserOnly>
  );
};

export default MathEquation;