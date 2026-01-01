"""
Interactive menu system for the task marking CLI application.
"""

from typing import Optional
from .models import TaskItem, TaskList


class MarkMenuSystem:
    """Handles the interactive menu interface for the task marking application."""

    def __init__(self, task_list: TaskList):
        self.task_list = task_list
        self.running = True

    def display_menu(self):
        """Display the main menu with numbered options."""
        print("\n" + "="*50)
        print("Welcome to the Interactive Todo Application!")
        print("="*50)
        print("Main Menu:")
        print("1) Add task")
        print("2) View tasks")
        print("3) Update task")
        print("4) Delete task")
        print("5) Mark task")
        print("6) Exit")
        print("="*50)

    def get_user_choice(self) -> Optional[int]:
        """Get and validate user menu choice."""
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            if not choice:
                print("Error: Please enter a number between 1 and 6.")
                return None

            choice_num = int(choice)
            if 1 <= choice_num <= 6:
                return choice_num
            else:
                print("Error: Please enter a number between 1 and 6.")
                return None
        except ValueError:
            print("Error: Please enter a valid number between 1 and 6.")
            return None

    def handle_add_task(self):
        """Handle adding a new task item."""
        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Title cannot be empty.")
            return

        description = input("Enter task description: ").strip()
        if not description:
            print("Error: Description cannot be empty.")
            return

        item = self.task_list.add_item(title, description)
        print(f"Added: {item}")

    def handle_view_tasks(self):
        """Handle viewing all task items."""
        items = self.task_list.list_items()
        if not items:
            print("\nNo tasks found.")
        else:
            print("\nTASK LIST:")
            for item in items:
                print(f"  {item}")

    def handle_update_task(self):
        """Handle updating a task item."""
        if not self.task_list.list_items():
            print("\nNo tasks available to update.")
            return

        self.handle_view_tasks()
        try:
            item_id = input("\nEnter the ID of the task to update: ").strip()
            if not item_id:
                print("Error: Please enter a valid ID.")
                return

            item_id = int(item_id)
            # Validate that the item exists before attempting to update it
            item = self.task_list.get_item(item_id)
            if item is None:
                print(f"Error: Task with ID {item_id} does not exist.")
                return

            print(f"Current task: {item}")
            print("Enter new values (press Enter to keep current value):")

            new_title = input(f"New title (current: '{item.title}'): ").strip()
            if new_title == "":
                new_title = None  # Keep current title

            new_description = input(f"New description (current: '{item.description}'): ").strip()
            if new_description == "":
                new_description = None  # Keep current description

            # Update the task
            success = self.task_list.update_item(item_id, new_title, new_description)
            if success:
                updated_item = self.task_list.get_item(item_id)
                print(f"Updated: {updated_item}")
            else:
                print(f"Error: Failed to update task with ID {item_id}.")

        except ValueError:
            print("Error: Please enter a valid ID number.")

    def handle_mark_task(self):
        """Handle marking a task as complete or incomplete."""
        if not self.task_list.list_items():
            print("\nNo tasks available to mark.")
            return

        self.handle_view_tasks()
        try:
            item_id = input("\nEnter the ID of the task to mark: ").strip()
            if not item_id:
                print("Error: Please enter a valid ID.")
                return

            item_id = int(item_id)
            # Validate that the item exists before attempting to mark it
            item = self.task_list.get_item(item_id)
            if item is None:
                print(f"Error: Task with ID {item_id} does not exist.")
                return

            print(f"Selected task: {item}")
            print("Choose marking option:")
            print("1) Mark as complete")
            print("2) Mark as incomplete")

            choice = input("Enter your choice (1-2): ").strip()
            if choice == "1":
                success = self.task_list.mark_as_complete(item_id)
                if success:
                    updated_item = self.task_list.get_item(item_id)
                    print(f"Marked as complete: {updated_item}")
                else:
                    print(f"Error: Failed to mark task with ID {item_id} as complete.")
            elif choice == "2":
                success = self.task_list.mark_as_incomplete(item_id)
                if success:
                    updated_item = self.task_list.get_item(item_id)
                    print(f"Marked as incomplete: {updated_item}")
                else:
                    print(f"Error: Failed to mark task with ID {item_id} as incomplete.")
            else:
                print("Error: Please enter 1 or 2.")

        except ValueError:
            print("Error: Please enter a valid ID number.")

    def handle_delete_task(self):
        """Handle deleting a task item."""
        if not self.task_list.list_items():
            print("\nNo tasks available to delete.")
            return

        self.handle_view_tasks()
        try:
            item_id = input("\nEnter the ID of the task to delete: ").strip()
            if not item_id:
                print("Error: Please enter a valid ID.")
                return

            item_id = int(item_id)
            # Validate that the item exists before attempting to delete it
            item = self.task_list.get_item(item_id)
            if item is None:
                print(f"Error: Task with ID {item_id} does not exist.")
                return

            success = self.task_list.delete_item(item_id)
            if success:
                print(f"Deleted task with ID {item_id}.")
            else:
                print(f"Error: Failed to delete task with ID {item_id}.")

        except ValueError:
            print("Error: Please enter a valid ID number.")

    def handle_exit(self):
        """Handle application exit."""
        print("\nThank you for using the Task Marking Application!")
        print("Goodbye!")
        self.running = False

    def execute_choice(self, choice: int):
        """Execute the action based on user choice."""
        if choice == 1:
            self.handle_add_task()
        elif choice == 2:
            self.handle_view_tasks()
        elif choice == 3:
            self.handle_update_task()
        elif choice == 4:
            self.handle_delete_task()
        elif choice == 5:
            self.handle_mark_task()
        elif choice == 6:
            self.handle_exit()