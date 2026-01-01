---
description: "Task list for Interactive Task Marking and Display implementation"
---

# Tasks: Interactive Task Marking and Display

**Input**: Design documents from `/specs/todo/`
**Prerequisites**: plan_interactive_marking.md (required), spec_interactive_marking.md (required for user stories)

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

- [ ] T301 [P] Create marking menu module src/todo/mark_menu.py
- [ ] T302 [P] Create main marking executable todo_marking.py at repository root
- [ ] T303 [P] Update project structure to support marking mode

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T304 Update TaskItem model with enhanced display format in src/todo/models.py
- [ ] T305 Add marking functionality to TaskList model in src/todo/models.py
- [ ] T306 Create main application loop structure in src/todo/main.py
- [ ] T307 Connect marking CLI to menu system in src/todo/cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Display with Status Markers (Priority: P1) 🎯 MVP

**Goal**: Implement task display with status markers in format "[STATUS] ID → Title"

**Independent Test**: User can view tasks and see them with proper status markers

### Tests for User Story 1
- [ ] T308 [P] [US1] Unit test for task display format in tests/test_marking_todo.py
- [ ] T309 [P] [US1] Unit test for status marker display in tests/test_marking_todo.py

### Implementation for User Story 1
- [ ] T310 [US1] Update TaskItem display format to "[STATUS] ID → Title" in src/todo/models.py
- [ ] T311 [US1] Implement [ ] marker for unmarked tasks in src/todo/models.py
- [ ] T312 [US1] Implement [O] marker for completed tasks in src/todo/models.py
- [ ] T313 [US1] Implement [X] marker for incomplete tasks in src/todo/models.py
- [ ] T314 [US1] Update view functionality to use new format in src/todo/cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Single Mark Task Menu Option (Priority: P1)

**Goal**: Implement single "Mark task" option with complete/incomplete selection

**Independent Test**: User can select mark task option and choose complete or incomplete

### Tests for User Story 2
- [ ] T315 [P] [US2] Unit test for marking as complete in tests/test_marking_todo.py
- [ ] T316 [P] [US2] Unit test for marking as incomplete in tests/test_marking_todo.py
- [ ] T317 [P] [US2] Unit test for invalid input handling in tests/test_marking_todo.py

### Implementation for User Story 2
- [ ] T318 [US2] Implement mark task option in menu system in src/todo/mark_menu.py
- [ ] T319 [US2] Implement marking choice prompt (complete/incomplete) in src/todo/mark_menu.py
- [ ] T320 [US2] Implement update task status functionality in src/todo/models.py
- [ ] T321 [US2] Connect marking functionality to interactive CLI in src/todo/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T322 [P] Update main menu options to 1-6 in src/todo/mark_menu.py
- [ ] T323 [P] Add error handling for invalid marking choices in src/todo/cli.py
- [ ] T324 [P] Add user prompts and feedback messages in src/todo/mark_menu.py
- [ ] T325 [P] Update documentation for marking mode in README.md
- [ ] T326 Run all marking tests to ensure functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Within Each User Story

- Models before services
- Core implementation before CLI integration
- Story complete before moving to next priority