import React, { useEffect, useRef } from 'react';
import mermaid from 'mermaid';

const MermaidDiagram = ({ chart }) => {
  const containerRef = useRef(null);
  const id = useRef(`mermaid-${Date.now()}-${Math.floor(Math.random() * 10000)}`);

  useEffect(() => {
    if (containerRef.current) {
      mermaid.mermaidAPI.render(
        id.current,
        chart,
        (svgCode) => {
          if (containerRef.current) {
            containerRef.current.innerHTML = svgCode;
          }
        }
      );
    }
  }, [chart]);

  return <div ref={containerRef} className="mermaid" />;
};

export default MermaidDiagram;