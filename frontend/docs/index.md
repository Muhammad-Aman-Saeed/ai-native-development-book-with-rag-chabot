---
title: Home
slug: /
hide_table_of_contents: true
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import Link from '@docusaurus/Link';
import HideTOC from '../src/components/HideTOC';

<HideTOC />

# AI-native Textbook: Physical AI & Humanoid Robotics

<!-- SECTION 1: HERO (FULL WIDTH) -->
<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '5rem 0', marginBottom: '4rem', boxShadow: '0 4px 6px rgba(0,0,0,0.1)', borderRadius: '12px'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.8rem', color: '#00d4ff', marginBottom: '1.5rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  AI-native Textbook: Physical AI & Humanoid Robotics
</h1>

<p class="hero__subtitle" style={{fontSize: '1.6rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 2.5rem', lineHeight: '1.6'}}>
  An interactive textbook with embedded RAG chatbot for next-generation robotics education
</p>

<div style={{display: 'flex', justifyContent: 'center', gap: '1.5rem', marginTop: '2rem', flexWrap: 'wrap'}}>
  <Link to="/intro" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Get Started → Introduction
  </Link>
</div>

</div>

</div>

<!-- SECTION 2: COURSE MODULES (CARD GRID) -->
<div id="course-modules" class="container" style={{maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h2 class="text--center margin-bottom--xl" style={{fontSize: '2.2rem', color: 'var(--ifm-heading-color)', fontWeight: '600', marginBottom: '3rem'}}>
  Course Modules
</h2>

<div class="row" style={{display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '2rem', marginBottom: '4rem'}}>

<div class="col" style={{margin: '0'}}>

<Link to="/module1/intro-to-ros2" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', transition: 'all 0.3s ease', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>

<div class="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>🤖</div>

<h3 class="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Module 1</h3>

<p class="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>The Robotic Nervous System (ROS 2)</p>

</Link>

</div>

<div class="col" style={{margin: '0'}}>

<Link to="/module2/digital-twin-intro" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', transition: 'all 0.3s ease', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>

<div class="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>🎮</div>

<h3 class="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Module 2</h3>

<p class="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>The Digital Twin (Gazebo & Unity)</p>

</Link>

</div>

<div class="col" style={{margin: '0'}}>

<Link to="/module3/ai-robot-brain-intro" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', transition: 'all 0.3s ease', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>

<div class="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>🧠</div>

<h3 class="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Module 3</h3>

<p class="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>The AI-Robot Brain (NVIDIA Isaac™)</p>

</Link>

</div>

<div class="col" style={{margin: '0'}}>

<Link to="/module4/capstone-project" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', transition: 'all 0.3s ease', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>

<div class="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>🎯</div>

<h3 class="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Module 4</h3>

<p class="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>Vision-Language-Action (VLA) + Capstone</p>

</Link>

</div>

</div>

<!-- SECTION 3: INTERACTIVE LEARNING FEATURES (CARDS) -->
<h2 class="text--center margin-bottom--xl" style={{fontSize: '2.2rem', color: 'var(--ifm-heading-color)', fontWeight: '600', marginBottom: '3rem'}}>
  Interactive Learning Features
</h2>

<div class="row" style={{display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '2rem', marginBottom: '4rem'}}>

<div className="col" style={{margin: '0'}}>

<Link to="/intro" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>
<div className="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>🤖</div>

<h3 className="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Embedded RAG Chatbot</h3>

<p className="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>Ask questions and get answers based on the textbook content</p>

</Link>

</div>

<div className="col" style={{margin: '0'}}>

<Link to="/module1/ros2-concepts" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>
<div className="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>💻</div>

<h3 className="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Hands-on Code Examples</h3>

<p className="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>Practical implementations with step-by-step explanations</p>

</Link>

</div>

<div className="col" style={{margin: '0'}}>

<Link to="/module3/perception-systems" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>
<div className="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>📊</div>

<h3 className="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>System Diagrams & Visuals</h3>

<p className="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>Visual representations of complex robotic systems</p>

</Link>

</div>

<div className="col" style={{margin: '0'}}>

<Link to="/assessments/weekly-breakdown" className="card" style={{textDecoration: 'none', height: '100%', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', padding: '2rem', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', color: 'var(--ifm-font-color-base)'}} onMouseEnter={(e) => e.currentTarget.style.transform = 'translateY(-5px)'} onMouseLeave={(e) => e.currentTarget.style.transform = 'translateY(0)'}>
<div className="feature-card-icon" style={{fontSize: '3rem', marginBottom: '1.5rem'}}>📝</div>

<h3 className="text--center" style={{fontSize: '1.5rem', fontWeight: '600', color: 'var(--ifm-heading-color)', marginBottom: '1rem'}}>Assessments & Exercises</h3>

<p className="text--center" style={{color: 'var(--ifm-color-emphasis-600)', marginBottom: '0'}}>Quizzes with immediate feedback and detailed explanations</p>

</Link>

</div>

</div>

<!-- SECTION 4: FINAL CTA -->
<div className="text--center" style={{padding: '3rem 2rem', backgroundColor: 'var(--ifm-card-background-color)', borderRadius: '12px', margin: '0 auto 4rem', border: '1px solid var(--ifm-color-emphasis-200)', boxShadow: '0 4px 8px rgba(0,0,0,0.05)', maxWidth: '800px'}}>

<p className="text--large" style={{fontSize: '1.5rem', fontWeight: '500', color: 'var(--ifm-font-color-base)', marginBottom: '2rem'}}>Ready to start learning?</p>

<Link to="/intro" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
  Start with Introduction
</Link>

</div>

</div>
