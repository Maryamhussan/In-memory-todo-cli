"""
Models for the todo CLI application.
"""

from typing import List, Optional


class TaskItem:
    """Represents a single task item."""

    def __init__(self, id: int, title: str, description: str, completed: bool = False):
        self.id = id
        self.title = title
        self.description = description
        # Use the property setter for completed to ensure status is set correctly
        self._completed = completed
        # For the initial state, if completed=False, it's unmarked, not incomplete
        # Only explicitly marked tasks should show as [X] or [O]
        if completed:
            self._status = 'completed'  # Marked as complete
        else:
            self._status = 'unmarked'  # New task, not yet marked

    @property
    def completed(self):
        return self._completed

    @completed.setter
    def completed(self, value: bool):
        self._completed = value
        # If completed is being set directly, update status accordingly
        # Only update status if it's not already set to a specific state
        if value:
            self._status = 'completed'
        else:
            # If setting to False, and current status is 'completed', then change to 'incomplete'
            # If it was 'unmarked', keep it as 'unmarked' to maintain the initial state
            if self._status == 'completed':
                self._status = 'incomplete'

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value: str):
        self._status = value

    def __str__(self) -> str:
        # Display format: ID -> [STATUS] -> Title
        status_marker = self.get_status_marker()
        return f"{self.id} -> [{status_marker}] -> {self.title}"

    def get_full_display(self) -> str:
        """Get the full display format: ID -> [STATUS] -> Title -> Description -> Status"""
        status_marker = self.get_status_marker()
        status_text = self.get_status_text()
        return f"{self.id} -> [{status_marker}] -> {self.title} -> {self.description} -> {status_text}"

    def get_status_marker(self) -> str:
        """Get the status marker based on completion state."""
        if self.status == 'completed':
            return "O"  # Completed
        elif self.status == 'incomplete':
            return "X"  # Incomplete
        else:  # unmarked
            return " "  # Unmarked (space for [ ])

    def get_status_text(self) -> str:
        """Get the status text based on completion state."""
        return "Complete" if self.completed else "Incomplete"

    def __repr__(self) -> str:
        return f"TaskItem(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"


class TaskList:
    """Manages a collection of task items in memory only (no persistence)."""

    def __init__(self):
        self._items: List[TaskItem] = []
        self._next_id = 1

    def add_item(self, title: str, description: str) -> TaskItem:
        """Add a new task item to the list."""
        item = TaskItem(id=self._next_id, title=title, description=description, completed=False)
        self._items.append(item)
        self._next_id += 1
        return item

    def list_items(self) -> List[TaskItem]:
        """Return all task items in the list."""
        return self._items.copy()

    def complete_item(self, item_id: int) -> bool:
        """Mark a task item as completed by ID. Returns True if successful."""
        for item in self._items:
            if item.id == item_id:
                item.completed = True
                item.status = 'completed'
                return True
        return False

    def delete_item(self, item_id: int) -> bool:
        """Delete a task item by ID. Returns True if successful."""
        for i, item in enumerate(self._items):
            if item.id == item_id:
                del self._items[i]
                return True
        return False

    def get_item(self, item_id: int) -> Optional[TaskItem]:
        """Get a task item by ID. Returns None if not found."""
        for item in self._items:
            if item.id == item_id:
                return item
        return None

    def update_item(self, item_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None) -> bool:
        """Update a task item by ID. Returns True if successful."""
        item = self.get_item(item_id)
        if item:
            if new_title is not None:
                item.title = new_title
            if new_description is not None:
                item.description = new_description
            return True
        return False

    def toggle_completion(self, item_id: int) -> bool:
        """Toggle the completion state of a task item by ID. Returns True if successful."""
        item = self.get_item(item_id)
        if item:
            # Toggle between completed and incomplete, but never back to unmarked
            if item.status == 'completed':
                item.completed = False
                item.status = 'incomplete'
            else:  # unmarked or incomplete -> mark as complete
                item.completed = True
                item.status = 'completed'
            return True
        return False

    def mark_as_complete(self, item_id: int) -> bool:
        """Mark a task item as complete by ID. Returns True if successful."""
        item = self.get_item(item_id)
        if item:
            item.completed = True
            item.status = 'completed'
            return True
        return False

    def mark_as_incomplete(self, item_id: int) -> bool:
        """Mark a task item as incomplete by ID. Returns True if successful."""
        item = self.get_item(item_id)
        if item:
            item.completed = False
            item.status = 'incomplete'
            return True
        return False