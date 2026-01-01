---
id: 1
title: Create Constitution
stage: constitution
date: 2025-12-25
surface: agent
model: gpt-4
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["constitution", "setup", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
/sp.constitution Project: AI-native textbook on Physical AI & Humanoid Robotics using Docusaurus with integrated RAG chatbot
Core principles:
- Technical accuracy and practical relevance for robotics education
- Engaging, interactive learning experience with AI-native features
- Premium visual design and user experience (VIP aesthetic: futuristic robotic theme, responsive, accessible)
- Modularity and extensibility for bonus features and future enhancements
- Reusability of intelligence (create subagents, skills, and patterns for book generation)
- Alignment with Panaversity standards for educational content
Key standards:
- Content structure: Strictly follow the provided course outline (Modules 1-4, hardware requirements, assessments)
- Markdown/MDX usage: Use MDX for interactive elements, Mermaid diagrams, LaTeX equations, code blocks with syntax highlighting
- Visual enhancements: Include relevant robot images, diagrams, and icons (🤖); premium theme with cyan-blue gradients, dark/light mode
- Code quality: All example code (Python, ROS 2 snippets) must be correct, tested where possible, and include explanations
- RAG chatbot: Functional, embedded in UI, answers based on book content (support selected text queries)
- Deployment: Fully deployable to GitHub Pages or Vercel with clean URLs
- Documentation: Clear setup instructions, sidebar navigation matching modules
Constraints:
- Base framework: Docusaurus classic template (TypeScript optional)
- Backend for RAG: FastAPI + Neon Postgres + Qdrant Cloud (free tier) + OpenAI embeddings/generation
- No external paid services beyond free tiers
- Bonus features treated as optional but structured for easy addition
Success criteria:
- Beautiful, professional site with robotic theme and smooth navigation
- All course modules fully written with high-quality explanations, code examples, and visuals
- Working embedded RAG chatbot that accurately answers book-related questions
- Full source code in GitHub repo, deployable and functional
- Maximizes hackathon points: Base + bonuses through reusable intelligence, auth/personalization where implemented
- Zero broken links, mobile-responsive, fast loading
```

## Response snapshot

I've successfully created the project constitution for the AI-native textbook on Physical AI & Humanoid Robotics. Here's my final summary:

**New Version**: 1.0.0 (Initial version)
**Bump Rationale**: This is the initial creation of the constitution for the AI-native textbook project, establishing the foundational principles and standards for development.

**Files Updated**:
- `.specify/memory/constitution.md` - Complete rewrite with project-specific principles

**Files Flagged for Manual Follow-up**:
- `.specify/templates/plan-template.md` - Constitution Check section needs alignment with new principles
- `.specify/templates/spec-template.md` - Requirements section should reflect new standards  
- `.specify/templates/tasks-template.md` - Task categorization should reflect new principles

**Suggested Commit Message**: 
`docs: create constitution for AI-native textbook on Physical AI & Humanoid Robotics v1.0.0`

The constitution fully captures your requirements for the AI-native textbook project, including the core principles of technical accuracy, engaging learning experience, premium design, modularity, reusability of intelligence, and alignment with Panaversity standards. It also details the content standards, technical requirements, development constraints, and success criteria you specified.

## Outcome

- ✅ Impact: Created comprehensive constitution for AI textbook project
- 🧪 Tests: none
- 📁 Files: 1 file created (.specify/memory/constitution.md)
- 🔁 Next prompts: Build Specification (as per handoff)
- 🧠 Reflection: Constitution successfully captures all specified requirements and principles

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A