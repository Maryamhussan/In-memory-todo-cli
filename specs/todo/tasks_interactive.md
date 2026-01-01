---
description: "Task list for Interactive In-Memory Todo CLI implementation"
---

# Tasks: Interactive In-Memory Todo CLI

**Input**: Design documents from `/specs/todo/`
**Prerequisites**: plan_interactive.md (required), spec_interactive.md (required for user stories)

**Tests**: Unit tests are included to ensure functionality.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T101 [P] Create interactive menu module src/todo/menu.py
- [ ] T102 [P] Create main interactive executable todo_interactive.py at repository root
- [ ] T103 [P] Update project structure to support interactive mode

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T104 Implement menu system with display and input handling in src/todo/menu.py
- [ ] T105 Add input validation functions for menu selections in src/todo/menu.py
- [ ] T106 Create main application loop structure in src/todo/main.py
- [ ] T107 Connect interactive CLI to menu system in src/todo/cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Interactive Menu Navigation (Priority: P1) 🎯 MVP

**Goal**: Implement basic interactive menu functionality

**Independent Test**: User can start application, see menu, select options, and exit

### Tests for User Story 1
- [ ] T108 [P] [US1] Unit test for menu display in tests/test_interactive_todo.py
- [ ] T109 [P] [US1] Unit test for input validation in tests/test_interactive_todo.py
- [ ] T110 [P] [US1] Unit test for application lifecycle in tests/test_interactive_todo.py

### Implementation for User Story 1
- [X] T111 [US1] Implement main menu display with numbered options in src/todo/menu.py
- [X] T112 [US1] Implement input validation and error handling in src/todo/menu.py
- [X] T113 [US1] Implement application main loop in src/todo/main.py
- [X] T114 [US1] Implement exit functionality in src/todo/menu.py
- [X] T115 [US1] Connect menu system to main application flow in src/todo/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Add and List Todo Items (Priority: P1)

**Goal**: Implement add and list functionality within the interactive menu

**Independent Test**: User can add items and list them within a single session

### Tests for User Story 2
- [ ] T116 [P] [US2] Unit test for adding todo items in interactive mode in tests/test_interactive_todo.py
- [ ] T117 [P] [US2] Unit test for listing todo items in interactive mode in tests/test_interactive_todo.py

### Implementation for User Story 2
- [X] T118 [US2] Implement add todo option in menu system in src/todo/menu.py
- [X] T119 [US2] Implement list todo option in menu system in src/todo/menu.py
- [X] T120 [US2] Connect add functionality to interactive CLI in src/todo/cli.py
- [X] T121 [US2] Connect list functionality to interactive CLI in src/todo/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Complete Todo Items (Priority: P2)

**Goal**: Implement complete functionality within the interactive menu

**Independent Test**: User can add items, mark them as completed, and see the status change within the same session

### Tests for User Story 3
- [ ] T122 [P] [US3] Unit test for completing todo items in interactive mode in tests/test_interactive_todo.py

### Implementation for User Story 3
- [X] T123 [US3] Implement complete todo option in menu system in src/todo/menu.py
- [X] T124 [US3] Connect complete functionality to interactive CLI in src/todo/cli.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todo Items (Priority: P3)

**Goal**: Implement delete functionality within the interactive menu

**Independent Test**: User can add items, delete them, and verify they no longer appear within the same session

### Tests for User Story 4
- [ ] T125 [P] [US4] Unit test for deleting todo items in interactive mode in tests/test_interactive_todo.py

### Implementation for User Story 4
- [X] T126 [US4] Implement delete todo option in menu system in src/todo/menu.py
- [X] T127 [US4] Connect delete functionality to interactive CLI in src/todo/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T128 [P] Add help option to menu in src/todo/menu.py
- [X] T129 [P] Add error handling for invalid todo IDs in src/todo/cli.py
- [X] T130 [P] Add user prompts and feedback messages in src/todo/menu.py
- [X] T131 [P] Add documentation for interactive mode in README.md
- [X] T132 Run all interactive tests to ensure functionality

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