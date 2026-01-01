---
description: "Task list for In-Memory Todo CLI implementation"
---

# Tasks: In-Memory Todo CLI

**Input**: Design documents from `/specs/todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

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

- [X] T001 [P] Create project structure per implementation plan
- [X] T002 [P] Create src/todo/ directory structure with __init__.py files
- [X] T003 Create main.py file as CLI entry point

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create TodoItem model in src/todo/models.py
- [X] T005 Create TodoList model in src/todo/models.py
- [X] T006 Create CLI command handlers in src/todo/cli.py
- [X] T007 Create basic CLI argument parsing in src/todo/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and List Todo Items (Priority: P1) 🎯 MVP

**Goal**: Implement basic functionality to add and list todo items

**Independent Test**: User can add items and list them to see all items with their status

### Tests for User Story 1
- [X] T008 [P] [US1] Unit test for adding todo items in tests/test_todo.py
- [X] T009 [P] [US1] Unit test for listing todo items in tests/test_todo.py

### Implementation for User Story 1
- [X] T010 [US1] Implement add_item method in TodoList model in src/todo/models.py
- [X] T011 [US1] Implement list_items method in TodoList model in src/todo/models.py
- [X] T012 [US1] Implement add command handler in src/todo/cli.py
- [X] T013 [US1] Implement list command handler in src/todo/cli.py
- [X] T014 [US1] Connect CLI commands to main.py entry point

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Complete Todo Items (Priority: P2)

**Goal**: Implement functionality to mark todo items as completed

**Independent Test**: User can add items, mark them as completed, and see the status change

### Tests for User Story 2
- [X] T015 [P] [US2] Unit test for completing todo items in tests/test_todo.py

### Implementation for User Story 2
- [X] T016 [US2] Implement complete_item method in TodoList model in src/todo/models.py
- [X] T017 [US2] Implement complete command handler in src/todo/cli.py
- [X] T018 [US2] Update list_items to show completion status in src/todo/models.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Delete Todo Items (Priority: P3)

**Goal**: Implement functionality to delete todo items

**Independent Test**: User can add items, delete them, and verify they no longer appear

### Tests for User Story 3
- [X] T019 [P] [US3] Unit test for deleting todo items in tests/test_todo.py

### Implementation for User Story 3
- [X] T020 [US3] Implement delete_item method in TodoList model in src/todo/models.py
- [X] T021 [US3] Implement delete command handler in src/todo/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T022 [P] Add help text and usage examples to CLI
- [X] T023 [P] Add error handling for invalid inputs
- [X] T024 [P] Add documentation in README.md
- [X] T025 [P] Create main executable todo.py at repository root
- [X] T026 Run all tests to ensure functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Within Each User Story

- Models before services
- Core implementation before CLI integration
- Story complete before moving to next priority