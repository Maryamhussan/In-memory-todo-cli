---
description: "Task list for Phase I In-Memory CLI Todo Application implementation"
---

# Tasks: Phase I — In-Memory CLI-Based Todo Application (Python)

**Input**: Design documents from `/specs-history/`
**Prerequisites**: plan-phase1-in-memory-cli-todo.md (required), spec-phase1-in-memory-cli-todo.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 [P] Create src directory structure with all required subdirectories
- [ ] T003 [P] Create __init__.py files in all directories: src/__init__.py, src/cli/__init__.py, src/core/__init__.py, src/models/__init__.py, src/store/__init__.py, src/utils/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Implement Task data model in src/models/task.py
- [ ] T005 [P] Implement in-memory store with CRUD operations in src/store/memory_store.py
- [ ] T006 [P] Implement todo service with business logic in src/core/todo_service.py
- [ ] T007 [P] Implement input validators in src/core/validators.py
- [ ] T008 [P] Implement shared helpers in src/utils/helpers.py
- [ ] T009 Create main application entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add a task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and description to the todo list

**Independent Test**: Can be fully tested by running the add command with title and description, then verifying the task exists in the list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Create test scenario for adding task to empty list in tests/test_add_task.py
- [ ] T011 [P] [US1] Create test scenario for adding task to existing list in tests/test_add_task.py

### Implementation for User Story 1

- [ ] T012 [US1] Implement CLI command parsing for 'add' in src/cli/commands.py
- [ ] T013 [US1] Implement task display formatting in src/cli/interface.py
- [ ] T014 [US1] Connect 'add' command to todo service in src/main.py
- [ ] T015 [US1] Test add functionality against acceptance scenarios

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View all tasks (Priority: P1)

**Goal**: Enable users to see all their tasks with their current status

**Independent Test**: Can be tested by adding tasks then running the view command to display all tasks.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [P] [US2] Create test scenario for viewing tasks in non-empty list in tests/test_view_tasks.py
- [ ] T017 [P] [US2] Create test scenario for viewing empty list in tests/test_view_tasks.py

### Implementation for User Story 2

- [ ] T018 [US2] Implement CLI command parsing for 'list' in src/cli/commands.py
- [ ] T019 [US2] Implement task listing display formatting in src/cli/interface.py
- [ ] T020 [US2] Connect 'list' command to todo service in src/main.py
- [ ] T021 [US2] Test list functionality against acceptance scenarios

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update a task (Priority: P2)

**Goal**: Enable users to modify the title or description of an existing task

**Independent Test**: Can be tested by adding a task, updating it, then viewing to confirm changes.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T022 [P] [US3] Create test scenario for updating task title in tests/test_update_task.py
- [ ] T023 [P] [US3] Create test scenario for updating task description in tests/test_update_task.py

### Implementation for User Story 3

- [ ] T024 [US3] Implement CLI command parsing for 'update' in src/cli/commands.py
- [ ] T025 [US3] Connect 'update' command to todo service in src/main.py
- [ ] T026 [US3] Test update functionality against acceptance scenarios

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete a task (Priority: P2)

**Goal**: Enable users to remove a task from their todo list

**Independent Test**: Can be tested by adding tasks, deleting one, then viewing to confirm removal.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T027 [P] [US4] Create test scenario for deleting existing task in tests/test_delete_task.py
- [ ] T028 [P] [US4] Create test scenario for deleting non-existent task in tests/test_delete_task.py

### Implementation for User Story 4

- [ ] T029 [US4] Implement CLI command parsing for 'delete' in src/cli/commands.py
- [ ] T030 [US4] Connect 'delete' command to todo service in src/main.py
- [ ] T031 [US4] Test delete functionality against acceptance scenarios

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Mark task complete/incomplete (Priority: P2)

**Goal**: Enable users to mark a task as complete or incomplete

**Independent Test**: Can be tested by adding tasks, marking them complete/incomplete, then viewing to confirm status change.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T032 [P] [US5] Create test scenario for marking task as complete in tests/test_complete_task.py
- [ ] T033 [P] [US5] Create test scenario for marking task as incomplete in tests/test_complete_task.py

### Implementation for User Story 5

- [ ] T034 [US5] Implement CLI command parsing for 'complete' in src/cli/commands.py
- [ ] T035 [US5] Implement CLI command parsing for 'incomplete' in src/cli/commands.py
- [ ] T036 [US5] Connect 'complete' and 'incomplete' commands to todo service in src/main.py
- [ ] T037 [US5] Test complete/incomplete functionality against acceptance scenarios

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: CLI Integration and Error Handling

**Purpose**: Complete the CLI integration and implement error handling for all commands

- [ ] T038 [P] Implement error handling for all commands in src/cli/interface.py
- [ ] T039 [P] Implement validation for all commands in src/core/validators.py
- [ ] T040 [P] Test all edge cases: non-existent tasks, invalid IDs, special characters
- [ ] T041 [P] Test all commands with invalid inputs and verify graceful error handling

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T042 [P] Documentation updates in README.md
- [ ] T043 Code cleanup and refactoring
- [ ] T044 [P] Final integration testing of all features
- [ ] T045 [P] CLI output formatting consistency check
- [ ] T046 Run quickstart validation with all acceptance scenarios

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **CLI Integration (Phase 8)**: Depends on all user stories being complete
- **Polish (Phase 9)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Core implementation before CLI integration
- Story complete before moving to next priority
- Each story should be independently completable and testable

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Stories 1 and 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add task)
4. Complete Phase 4: User Story 2 (View tasks)
5. **STOP and VALIDATE**: Test User Stories 1 and 2 independently
6. Deploy/demo if ready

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