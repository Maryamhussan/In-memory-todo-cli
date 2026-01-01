---
description: "Task list for Enhanced Interactive In-Memory Todo CLI implementation"
---

# Tasks: Enhanced Interactive In-Memory Todo CLI

**Input**: Design documents from `/specs/todo/`
**Prerequisites**: plan_interactive_enhanced.md (required), spec_interactive_enhanced.md (required for user stories)

**Tests**: Unit tests are included to ensure functionality.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure under `/src`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure with proper repository layout

- [X] T201 [P] Create enhanced menu module src/todo/menu.py with stable menu options
- [X] T202 [P] Create enhanced main executable todo_enhanced.py at repository root
- [X] T203 [P] Ensure all Python code resides under /src directory
- [ ] T204 [P] Set up UV for dependency management

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T205 Update TaskItem model with title field in src/todo/models.py
- [X] T206 Update TaskList model with enhanced functionality in src/todo/models.py
- [X] T207 Implement stable menu system with options 1-7 in src/todo/menu.py
- [X] T208 Create main application loop structure in src/todo/main.py
- [X] T209 Connect enhanced CLI to menu system in src/todo/cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Interactive Menu Navigation (Priority: P1) 🎯 MVP

**Goal**: Implement basic interactive menu functionality with stable numbering

**Independent Test**: User can start application, see stable menu (1-7), select options, and exit

### Tests for User Story 1
- [X] T210 [P] [US1] Unit test for stable menu display in tests/test_enhanced_interactive_todo.py
- [X] T211 [P] [US1] Unit test for input validation in tests/test_enhanced_interactive_todo.py
- [X] T212 [P] [US1] Unit test for application lifecycle in tests/test_enhanced_interactive_todo.py

### Implementation for User Story 1
- [X] T213 [US1] Implement main menu display with stable numbered options 1-7 in src/todo/menu.py
- [X] T214 [US1] Implement input validation and error handling for menu 1-7 in src/todo/menu.py
- [X] T215 [US1] Implement application main loop in src/todo/main.py
- [X] T216 [US1] Implement exit functionality in src/todo/menu.py
- [X] T217 [US1] Connect menu system to main application flow in src/todo/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Display with Required Format (Priority: P1)

**Goal**: Implement task display with required format: ID → Title → Description → Status

**Independent Test**: User can view tasks and see them in the required format with explicit status

### Tests for User Story 2
- [X] T218 [P] [US2] Unit test for task display format in tests/test_enhanced_interactive_todo.py
- [X] T219 [P] [US2] Unit test for explicit status display in tests/test_enhanced_interactive_todo.py

### Implementation for User Story 2
- [X] T220 [US2] Update TaskItem model to include title field in src/todo/models.py
- [X] T221 [US2] Implement required display format in TaskItem.__str__ in src/todo/models.py
- [X] T222 [US2] Ensure status displays as "Complete" or "Incomplete" in src/todo/models.py
- [X] T223 [US2] Update list display functionality to use new format in src/todo/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Add and Update Tasks (Priority: P1)

**Goal**: Implement add and update functionality with flexible options

**Independent Test**: User can add tasks and update tasks in various ways (title only, description only, both)

### Tests for User Story 3
- [X] T224 [P] [US3] Unit test for adding tasks in tests/test_enhanced_interactive_todo.py
- [X] T225 [P] [US3] Unit test for updating task title only in tests/test_enhanced_interactive_todo.py
- [X] T226 [P] [US3] Unit test for updating task description only in tests/test_enhanced_interactive_todo.py
- [X] T227 [P] [US3] Unit test for updating both title and description in tests/test_enhanced_interactive_todo.py
- [X] T228 [P] [US3] Unit test for invalid ID handling in tests/test_enhanced_interactive_todo.py

### Implementation for User Story 3
- [X] T229 [US3] Implement add task functionality in src/todo/models.py
- [X] T230 [US3] Implement update task functionality (title only) in src/todo/models.py
- [X] T231 [US3] Implement update task functionality (description only) in src/todo/models.py
- [X] T232 [US3] Implement update task functionality (both) in src/todo/models.py
- [X] T233 [US3] Implement update task option in menu system in src/todo/menu.py
- [X] T234 [US3] Connect update functionality to interactive CLI in src/todo/cli.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Toggle Task Completion (Priority: P2)

**Goal**: Implement toggle completion functionality (reversible)

**Independent Test**: User can toggle task completion state in both directions

### Tests for User Story 4
- [X] T235 [P] [US4] Unit test for toggling incomplete to complete in tests/test_enhanced_interactive_todo.py
- [X] T236 [P] [US4] Unit test for toggling complete to incomplete in tests/test_enhanced_interactive_todo.py
- [X] T237 [P] [US4] Unit test for invalid ID handling in tests/test_enhanced_interactive_todo.py

### Implementation for User Story 4
- [X] T238 [US4] Implement toggle completion functionality in src/todo/models.py
- [X] T239 [US4] Implement toggle task option in menu system in src/todo/menu.py
- [X] T240 [US4] Connect toggle functionality to interactive CLI in src/todo/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T241 [P] Add help option to menu (option 7) in src/todo/menu.py
- [X] T242 [P] Add error handling for invalid task IDs in src/todo/cli.py
- [X] T243 [P] Add user prompts and feedback messages in src/todo/menu.py
- [X] T244 [P] Update documentation for enhanced mode in README.md
- [X] T245 [P] Update repository structure documentation in README.md
- [X] T246 Run all enhanced interactive tests to ensure functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Within Each User Story

- Models before services
- Core implementation before CLI integration
- Story complete before moving to next priority