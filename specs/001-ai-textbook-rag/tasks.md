---

description: "Task list for AI-native Textbook on Physical AI & Humanoid Robotics with Embedded RAG Chatbot"
---

# Tasks: AI-native Textbook on Physical AI & Humanoid Robotics with Embedded RAG Chatbot

**Input**: Design documents from `/specs/001-ai-textbook-rag/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web application**: `backend/src/`, `frontend/src/`
- **Backend**: FastAPI application for RAG functionality
- **Frontend**: Docusaurus site for textbook content
- **Shared**: Configuration and documentation files

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure with backend and frontend directories
- [X] T002 Initialize Git repository with proper .gitignore for Python and Node.js
- [X] T003 [P] Setup backend: Create backend directory with requirements.txt, pyproject.toml
- [X] T004 [P] Setup frontend: Create frontend directory with package.json, docusaurus config
- [X] T005 Create .env file template with all required environment variables
- [X] T006 Create README.md with project overview and setup instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T007 Setup database schema and migrations framework for Neon Postgres
- [X] T008 [P] Configure Qdrant client and connection management in backend
- [X] T009 [P] Setup Cohere/OpenAI embedding client with fallback mechanism
- [X] T010 Create base models for Textbook Content, Content Chunk, and Module entities
- [X] T011 Configure error handling and logging infrastructure for backend
- [X] T012 Setup environment configuration management with validation
- [X] T013 Create base API router structure with health check endpoint
- [X] T014 Configure CORS settings for frontend-backend communication

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Access Interactive Textbook Content (Priority: P1) 🎯 MVP

**Goal**: Deliver a complete, well-structured textbook with all four modules (ROS 2, Digital Twin, AI-Robot Brain, VLA+Capstone) with proper navigation and readable content that follows the course outline.

**Independent Test**: The system delivers a complete, well-structured textbook with all four modules with proper navigation and readable content that follows the course outline.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [X] T015 [P] [US1] Contract test for /content/modules endpoint in tests/contract/test_content.py
- [X] T016 [P] [US1] Contract test for /content/{module_id}/pages endpoint in tests/contract/test_content.py
- [X] T017 [P] [US1] Contract test for /content/search endpoint in tests/contract/test_content.py
- [X] T018 [P] [US1] Integration test for textbook content navigation in tests/integration/test_content_navigation.py

### Implementation for User Story 1

- [X] T019 [P] [US1] Create Module model in backend/src/models/module.py
- [X] T020 [P] [US1] Create Textbook Content model in backend/src/models/textbook_content.py
- [X] T021 [P] [US1] Create Content Chunk model in backend/src/models/content_chunk.py
- [X] T022 [US1] Create Module service in backend/src/services/module_service.py
- [X] T023 [US1] Create Content service in backend/src/services/content_service.py
- [X] T024 [US1] Implement /content/modules endpoint in backend/src/api/content.py
- [X] T025 [US1] Implement /content/{module_id}/pages endpoint in backend/src/api/content.py
- [X] T026 [US1] Implement /content/search endpoint in backend/src/api/content.py
- [X] T027 [US1] Create content ingestion script in backend/src/scripts/ingest_content.py
- [X] T028 [US1] Create Docusaurus configuration with textbook structure in frontend/docusaurus.config.js
- [X] T029 [US1] Create textbook content pages in frontend/docs/ following course outline
- [X] T030 [US1] Add MDX components for equations, diagrams, and code examples in frontend/src/components/
- [X] T031 [US1] Implement navigation sidebar with all modules and chapters
- [X] T032 [US1] Add LaTeX equation rendering support in frontend
- [X] T033 [US1] Add Mermaid diagram support in frontend
- [X] T034 [US1] Add syntax highlighting for Python, ROS 2, and bash code blocks
- [X] T035 [US1] Add images of robots, sensors, and simulations to content
- [X] T036 [US1] Create Hardware Requirements page with updated pricing in frontend/docs/hardware-requirements.mdx
- [X] T037 [US1] Create Assessments and Weekly Breakdown pages in frontend/docs/

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Query Content with RAG Chatbot (Priority: P1)

**Goal**: Provide a fully functional chatbot that accurately answers questions about the textbook content with responses grounded in the actual text.

**Independent Test**: The system provides a fully functional chatbot that accurately answers questions about the textbook content with responses grounded in the actual text.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T038 [P] [US2] Contract test for /chat/query endpoint in tests/contract/test_chat.py
- [X] T039 [P] [US2] Contract test for /chat/session/{session_id}/history endpoint in tests/contract/test_chat.py
- [X] T040 [P] [US2] Integration test for RAG functionality in tests/integration/test_rag.py
- [X] T041 [P] [US2] Integration test for selected text queries in tests/integration/test_selected_text.py

### Implementation for User Story 2

- [X] T042 [P] [US2] Create User Query model in backend/src/models/user_query.py
- [X] T043 [P] [US2] Create Chatbot Response model in backend/src/models/chatbot_response.py
- [X] T044 [US2] Create Chat service in backend/src/services/chat_service.py
- [X] T045 [US2] Implement content chunking logic with metadata in backend/src/services/chunking_service.py
- [X] T046 [US2] Implement embedding generation and storage in backend/src/services/embedding_service.py
- [X] T047 [US2] Implement RAG retrieval logic in backend/src/services/retrieval_service.py
- [X] T048 [US2] Implement /chat/query endpoint in backend/src/api/chat.py
- [X] T049 [US2] Implement /chat/session/{session_id}/history endpoint in backend/src/api/chat.py
- [X] T050 [US2] Implement content indexing endpoint in backend/src/api/content.py
- [X] T051 [US2] Create content indexing script in backend/src/scripts/index_content.py
- [X] T052 [US2] Create chat history management in backend/src/services/history_service.py
- [X] T053 [US2] Add query validation and sanitization in backend/src/api/chat.py
- [X] T054 [US2] Create React chatbot component in frontend/src/components/ChatbotWidget.jsx
- [X] T055 [US2] Integrate chatbot with Docusaurus layout in frontend/src/theme/Layout.jsx
- [X] T056 [US2] Implement selected text query functionality in frontend/src/components/ChatbotWidget.jsx
- [X] T057 [US2] Add chat UI with premium styling in frontend/src/components/ChatbotWidget.jsx
- [X] T058 [US2] Add source attribution for chatbot responses in frontend/src/components/ChatbotWidget.jsx
- [X] T059 [US2] Implement chat session management in frontend/src/components/ChatbotWidget.jsx

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Experience Premium UI/UX (Priority: P2)

**Goal**: Deliver a beautiful, professional site with a cohesive robotic theme, responsive design, and accessibility features that work across devices.

**Independent Test**: The system delivers a beautiful, professional site with a futuristic robotic theme, responsive design, and accessibility features that work across devices.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T060 [P] [US3] Accessibility tests for textbook content in tests/accessibility/
- [X] T061 [P] [US3] Responsive design tests across device sizes in tests/ui/
- [X] T062 [P] [US3] Theme switching tests in tests/ui/

### Implementation for User Story 3

- [X] T063 [P] [US3] Create custom Docusaurus theme with robotic aesthetic in frontend/src/theme/
- [X] T064 [P] [US3] Implement cyan-blue accent color scheme in frontend/src/css/custom.css
- [X] T065 [US3] Implement dark/light mode toggle in frontend/src/components/ThemeToggle.jsx
- [X] T066 [US3] Create robot-themed icons and assets for frontend/static/img/
- [X] T067 [US3] Implement responsive design for all textbook pages in frontend/src/css/custom.css
- [X] T068 [US3] Add accessibility features (ARIA labels, keyboard navigation) in frontend/src/theme/
- [X] T069 [US3] Optimize images and assets for fast loading in frontend/static/img/
- [X] T070 [US3] Implement loading states and animations in frontend/src/components/
- [X] T071 [US3] Create premium styling for chatbot widget in frontend/src/components/ChatbotWidget.jsx
- [X] T072 [US3] Implement smooth transitions and hover effects in frontend/src/css/custom.css
- [X] T073 [US3] Add WCAG compliance features in frontend/src/theme/
- [X] T074 [US3] Optimize for mobile and tablet experiences in frontend/src/css/custom.css

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Deploy and Access Content (Priority: P2)

**Goal**: The system can be deployed to a hosting platform with zero broken links and fast loading times, as verified by deployment and testing procedures.

**Independent Test**: The system can be deployed to a hosting platform with zero broken links and fast loading times, as verified by deployment and testing procedures.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T075 [P] [US4] Deployment validation script in tests/deployment/
- [X] T076 [P] [US4] Broken link checker in tests/deployment/
- [X] T077 [P] [US4] Performance tests for loading times in tests/performance/

### Implementation for User Story 4

- [X] T078 [P] [US4] Create deployment configuration for backend (Dockerfile, docker-compose.yml)
- [X] T079 [P] [US4] Create deployment configuration for frontend (Dockerfile, docker-compose.yml)
- [X] T080 [US4] Create deployment scripts for GitHub Pages/Vercel in deploy/
- [X] T081 [US4] Implement build optimization for Docusaurus in frontend/docusaurus.config.js
- [X] T082 [US4] Create health check endpoints in backend/src/api/health.py
- [X] T083 [US4] Implement monitoring and logging for deployment in backend/src/utils/logging.py
- [X] T084 [US4] Create deployment documentation in docs/deployment.md
- [X] T085 [US4] Add CI/CD pipeline configuration in .github/workflows/
- [X] T086 [US4] Implement static asset optimization in frontend/docusaurus.config.js
- [X] T087 [US4] Add performance monitoring to backend in backend/src/middleware/performance.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Access Hardware Requirements and Assessments (Priority: P3)

**Goal**: System provides complete hardware requirements, assessments, and weekly breakdowns that are accurate and up-to-date.

**Independent Test**: The system provides complete hardware requirements, assessments, and weekly breakdowns that are accurate and up-to-date.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T088 [P] [US5] Contract test for hardware components API in tests/contract/test_hardware.py
- [X] T089 [P] [US5] Integration test for assessments in tests/integration/test_assessments.py

### Implementation for User Story 5

- [X] T090 [P] [US5] Create Hardware Component model in backend/src/models/hardware_component.py
- [X] T091 [P] [US5] Create Assessment model in backend/src/models/assessment.py
- [X] T092 [P] [US5] Create Weekly Schedule model in backend/src/models/weekly_schedule.py
- [X] T093 [US5] Create Hardware service in backend/src/services/hardware_service.py
- [X] T094 [US5] Create Assessment service in backend/src/services/assessment_service.py
- [X] T095 [US5] Create Weekly Schedule service in backend/src/services/schedule_service.py
- [X] T096 [US5] Implement hardware API endpoints in backend/src/api/hardware.py
- [X] T097 [US5] Implement assessment API endpoints in backend/src/api/assessment.py
- [X] T098 [US5] Create hardware requirements UI in frontend/src/components/HardwareRequirements.jsx
- [X] T099 [US5] Create assessment UI components in frontend/src/components/Assessment.jsx
- [X] T100 [US5] Create weekly schedule UI in frontend/src/components/WeeklySchedule.jsx
- [X] T101 [US5] Add current pricing information for hardware components (as of Dec 2025)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T102 [P] Documentation updates in docs/
- [X] T103 Code cleanup and refactoring
- [X] T104 Performance optimization across all stories
- [X] T105 [P] Additional unit tests in tests/unit/
- [X] T106 Security hardening
- [X] T107 Run quickstart.md validation
- [X] T108 Create content ingestion documentation in docs/content-ingestion.md
- [X] T109 Add API documentation with examples in docs/api.md
- [X] T110 Create troubleshooting guide in docs/troubleshooting.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for /content/modules endpoint in tests/contract/test_content.py"
Task: "Contract test for /content/{module_id}/pages endpoint in tests/contract/test_content.py"
Task: "Contract test for /content/search endpoint in tests/contract/test_content.py"
Task: "Integration test for textbook content navigation in tests/integration/test_content_navigation.py"

# Launch all models for User Story 1 together:
Task: "Create Module model in backend/src/models/module.py"
Task: "Create Textbook Content model in backend/src/models/textbook_content.py"
Task: "Create Content Chunk model in backend/src/models/content_chunk.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence