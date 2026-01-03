import React from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// Lazy load the chatbot component
const ChatbotWidget = React.lazy(() => import('../components/ChatbotWidget'));

function ClientRoot() {
  return (
    <React.Suspense fallback={null}>
      <ChatbotWidget />
    </React.Suspense>
  );
}

export default function Root({ children }) {
  return (
    <>
      {children}
      <BrowserOnly fallback={null}>
        {() => <ClientRoot />}
      </BrowserOnly>
    </>
  );
}