---
id: 007
title: marking-specification
stage: general
date: 2026-01-02
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: PC
command: sp.specify
labels: ["specification", "marking", "interactive", "cli"]
links:
  spec: specs/todo/spec_interactive_marking.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/todo/spec_interactive_marking.md
  - specs/todo/plan_interactive_marking.md
  - specs/todo/tasks_interactive_marking.md
tests:
  - null
---

## Prompt

```
Amend the Phase I interactive CLI specification for task marking
and display.

Task display rules:
- Each task is displayed in a clean, readable format:
  - [ ] 1 → Buy groceries
  - [ ] 2 → Write report
- Bracket shows status:
  - [ ] → unmarked (new task)
  - [O] → completed
  - [X] → incomplete
- ID appears immediately after the bracket
- Title appears after ID
- List all tasks in this readable format

Completion behavior:
- Replace separate "Mark complete" and "Mark incomplete" menu options
- Introduce a single "Mark task" option
- After selecting a task, prompt the user:
  1. Mark as complete
  2. Mark as incomplete
- Update task status according to user choice
- Invalid input handled gracefully

Menu requirements:
- Main menu MUST include:
  1. Add task
  2. View tasks
  3. Update task
  4. Delete task
  5. Mark task
  6. Exit

Constraints:
- No persistence
- No toggle logic
- Phase I scope unchanged

Output:
- New specification version (v5)
- Clear implementation rules for task display and single mark task menu
```

## Response snapshot

Created comprehensive specification for enhanced task marking and display functionality. The new specification includes:

- Task display with status markers ([ ], [O], [X]) in format "[STATUS] ID → Title"
- Single "Mark task" menu option replacing separate complete/incomplete options
- Marking choice prompt with "Mark as complete" or "Mark as incomplete" options
- Main menu with 6 options (1-6) as specified
- Input validation for marking choices
- Error handling for invalid inputs

Three new files were created:
- spec_interactive_marking.md: Complete feature specification with status markers and marking functionality
- plan_interactive_marking.md: Implementation plan for the marking features
- tasks_interactive_marking.md: Task breakdown for implementation of marking functionality

The specification maintains Phase I requirements (no persistence) while adding the requested display and marking behavior.

## Outcome

- ✅ Impact: Comprehensive task marking and display specification created
- 🧪 Tests: No tests created yet (will be created during implementation)
- 📁 Files: 3 new specification files created with marking requirements
- 🔁 Next prompts: Ready for implementation based on new spec
- 🧠 Reflection: Specification maintains in-memory requirement while adding requested marking features

## Evaluation notes (flywheel)

- Failure modes observed: None - all requirements align with constitution
- Graders run and results (PASS/FAIL): Specification complete
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implementation of marking CLI based on spec