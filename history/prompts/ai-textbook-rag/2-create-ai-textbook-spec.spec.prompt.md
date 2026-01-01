---
id: 2
title: Create AI Textbook Spec
stage: spec
date: 2025-12-25
surface: agent
model: gpt-4
feature: ai-textbook-rag
branch: 001-ai-textbook-rag
user: user
command: /sp.specify
labels: ["spec", "textbook", "ai", "rag", "education"]
links:
  spec: specs/001-ai-textbook-rag/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-ai-textbook-rag/spec.md
 - specs/001-ai-textbook-rag/checklists/requirements.md
tests:
 - none
---

## Prompt

```
/sp.specify AI-native Textbook: Physical AI & Humanoid Robotics with Embedded RAG Chatbot Target audience: - Advanced AI students and professionals transitioning to robotics - Panaversity / PIAIC / GIAIC students enrolled in the Physical AI & Humanoid Robotics capstone course - Robotics enthusiasts and educators seeking a modern, interactive textbook Focus: - Deliver a complete, high-quality, AI-native technical textbook that exactly follows the provided course outline - Provide hands-on, practical learning with code examples, diagrams, and simulations - Integrate a fully functional Retrieval-Augmented Generation (RAG) chatbot directly in the book UI that can answer questions using only the textbook content (including selected-text queries) Success criteria: - Beautiful, professional Docusaurus site with premium futuristic robotic theme (cyan-blue accents, dark/light mode, robot icons, responsive design) - Complete coverage of all modules exactly as specified: - Module 1: The Robotic Nervous System (ROS 2) - Module 2: The Digital Twin (Gazebo & Unity) - Module 3: The AI-Robot Brain (NVIDIA Isaac™) - Module 4: Vision-Language-Action (VLA) + Capstone - Hardware Requirements, Assessments, Weekly Breakdown - All chapters written in clear, engaging MDX with: - LaTeX equations where needed - Mermaid diagrams for architectures and flows - Syntax-highlighted code blocks (Python, ROS 2, bash) - Relevant images of robots, sensors, and simulations - Fully working embedded RAG chatbot that: - Uses provided credentials (Neon Postgres, Qdrant Cloud, Cohere/OpenAI-compatible embeddings) - Indexes all book content at build/deploy time - Answers questions accurately based on book text - Supports querying selected text on the page - Has a clean, floating UI widget with premium styling - Site deploys successfully to GitHub Pages or Vercel with zero broken links and fast loading - Clear README with setup, ingestion, and deployment instructions Constraints: - Framework: Docusaurus (classic template, TypeScript optional) - RAG Stack: - Vector store: Qdrant Cloud (using provided cluster ID, endpoint, and API key) - Database: Neon Serverless Postgres (using provided connection string) - Embeddings: Cohere (using provided API key) — fallback to OpenAI if needed - Backend: FastAPI (simple, production-ready) - Frontend chatbot: React component integrated into Docusaurus layout - Content must remain faithful to the original course details (no adding/removing modules) - All hardware prices and recommendations updated to reflect December 2025 reality - No paid services beyond free tiers of Neon, Qdrant, and Cohere Not building (for base deliverable): - User authentication / signup with Better-Auth - Per-user content personalization button - On-demand Urdu translation button - Advanced Claude subagents/skills beyond basic reusable patterns - Blog, search page, or versions features Bonus-ready structure: - Codebase organized to easily add authentication, personalization, and translation later for extra hackathon points
```

## Response snapshot

Created a comprehensive feature specification for the AI-native textbook project. The specification includes:

- 5 detailed user stories with priorities (P1-P3)
- 10 functional requirements (FR-001 through FR-010)
- 5 key entities identified
- 8 measurable success criteria (SC-001 through SC-008)
- Edge cases considered

The specification was made technology-agnostic by removing implementation details like MDX, LaTeX, Mermaid diagrams, and GitHub Pages/vercel references, replacing them with more general requirements. A quality checklist was also created and validated.

## Outcome

- ✅ Impact: Complete feature specification created for AI textbook project
- 🧪 Tests: none
- 📁 Files: 2 files created (spec.md, checklists/requirements.md)
- 🔁 Next prompts: Build Technical Plan (as per handoff)
- 🧠 Reflection: Specification successfully captures all requirements in a technology-agnostic way

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A