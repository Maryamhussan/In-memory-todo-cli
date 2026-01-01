"""
Unit tests for the interactive task marking CLI application.
"""

import sys
import os

# Add the src directory to the path so we can import the todo module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo.models import TaskList, TaskItem


def test_task_item_display_format():
    """Test TaskItem display format with status markers."""
    # Test unmarked task
    task = TaskItem(id=1, title="Test Task", description="Test Description", completed=False)

    # The display format should be "ID -> [ ] -> Title"
    expected_str = "1 -> [ ] -> Test Task"
    assert str(task) == expected_str

    # Test completed task
    task.completed = True
    expected_str = "1 -> [O] -> Test Task"
    assert str(task) == expected_str

    print("V test_task_item_display_format passed")


def test_task_item_status_markers():
    """Test TaskItem status markers."""
    # Test unmarked task
    task = TaskItem(id=1, title="Test Task", description="Test Description", completed=False)
    assert task.get_status_marker() == " "  # Space for [ ]
    assert task.get_status_text() == "Incomplete"

    # Test completed task
    task.completed = True
    assert task.get_status_marker() == "O"
    assert task.get_status_text() == "Complete"

    print("V test_task_item_status_markers passed")


def test_task_list_marking_functionality():
    """Test TaskList marking functionality."""
    task_list = TaskList()

    # Add a task
    task = task_list.add_item("Test Title", "Test Description")
    assert task.completed is False

    # Mark as complete
    success = task_list.mark_as_complete(1)
    assert success is True
    assert task.completed is True

    # Mark as incomplete
    success = task_list.mark_as_incomplete(1)
    assert success is True
    assert task.completed is False

    # Test marking non-existent task
    success = task_list.mark_as_complete(999)
    assert success is False

    success = task_list.mark_as_incomplete(999)
    assert success is False

    print("V test_task_list_marking_functionality passed")


def test_task_list_toggle_vs_mark():
    """Test difference between toggle and mark functionality."""
    task_list = TaskList()

    # Add a task (starts as incomplete)
    task = task_list.add_item("Test Title", "Test Description")
    assert task.completed is False

    # Toggle should make it complete
    success = task_list.toggle_completion(1)
    assert success is True
    assert task.completed is True

    # Toggle again should make it incomplete
    success = task_list.toggle_completion(1)
    assert success is True
    assert task.completed is False

    print("V test_task_list_toggle_vs_mark passed")


def test_task_list_operations():
    """Test basic TaskList operations."""
    task_list = TaskList()

    # Test adding a task
    task = task_list.add_item("Title 1", "Description 1")
    assert task.id == 1
    assert task.title == "Title 1"
    assert task.description == "Description 1"
    assert task.completed is False

    # Test listing tasks
    tasks = task_list.list_items()
    assert len(tasks) == 1
    assert tasks[0].id == 1

    # Test updating task
    success = task_list.update_item(1, new_title="New Title", new_description="New Description")
    assert success is True
    updated_task = task_list.get_item(1)
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"

    # Test deleting a task
    success = task_list.delete_item(1)
    assert success is True
    tasks = task_list.list_items()
    assert len(tasks) == 0

    print("V test_task_list_operations passed")


if __name__ == "__main__":
    print("Running task marking tests...")

    test_task_item_display_format()
    test_task_item_status_markers()
    test_task_list_marking_functionality()
    test_task_list_toggle_vs_mark()
    test_task_list_operations()

    print("\nAll marking tests passed! :)")