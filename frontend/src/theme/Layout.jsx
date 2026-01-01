import React from 'react';
import OriginalLayout from '@theme-original/Layout';
import ChatbotWidget from '../components/ChatbotWidget';
import WcagCompliance from './WcagCompliance';
import BackToTopButton from '../components/BackToTopButton';

export default function Layout(props) {
  return (
    <>
      <WcagCompliance />
      <OriginalLayout {...props} />
      <ChatbotWidget />
      <BackToTopButton />
    </>
  );
}