import React from 'react';
import Highlight, { defaultProps } from 'prism-react-renderer';

const CodeBlock = ({ children, className = '', language = '' }) => {
  const code = children.trim();

  // Extract language from className if not provided
  if (!language && className) {
    const match = className.match(/language-(\w+)/);
    if (match) {
      language = match[1];
    }
  }

  return (
    <Highlight 
      {...defaultProps} 
      code={code} 
      language={language.toLowerCase()} 
    >
      {({ className, style, tokens, getLineProps, getTokenProps }) => (
        <pre className={className} style={{ ...style, padding: '1rem', borderRadius: '4px' }}>
          {tokens.map((line, i) => (
            <div key={i} {...getLineProps({ line, key: i })}>
              {line.map((token, key) => (
                <span key={key} {...getTokenProps({ token, key })} />
              ))}
            </div>
          ))}
        </pre>
      )}
    </Highlight>
  );
};

export default CodeBlock;