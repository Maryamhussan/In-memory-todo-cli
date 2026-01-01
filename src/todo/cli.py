"""
CLI command handlers for the task application.
"""

import argparse
from typing import List
from .models import TaskList


def add_command(task_list: TaskList, title: str, description: str = ""):
    """Handle the add command."""
    item = task_list.add_item(title, description)
    print(f"Added task: {item}")


def list_command(task_list: TaskList):
    """Handle the list command."""
    items = task_list.list_items()
    if not items:
        print("No tasks found.")
    else:
        print("Task List:")
        for item in items:
            print(f"  {item}")


def complete_command(task_list: TaskList, item_id: int):
    """Handle the complete command."""
    success = task_list.complete_item(item_id)
    if success:
        item = task_list.get_item(item_id)
        if item:
            print(f"Completed: {item}")
    else:
        print(f"Error: Task with ID {item_id} not found.")


def delete_command(task_list: TaskList, item_id: int):
    """Handle the delete command."""
    success = task_list.delete_item(item_id)
    if success:
        print(f"Deleted task with ID {item_id}.")
    else:
        print(f"Error: Task with ID {item_id} not found.")


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI."""
    parser = argparse.ArgumentParser(description="In-memory Task CLI Application")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task item")
    add_parser.add_argument("title", type=str, help="Title of the task item")
    add_parser.add_argument("description", type=str, nargs='?', default="", help="Description of the task item")

    # List command
    list_parser = subparsers.add_parser("list", help="List all task items")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("id", type=int, help="ID of the task item to complete")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task item")
    delete_parser.add_argument("id", type=int, help="ID of the task item to delete")

    return parser


def handle_command(args) -> int:
    """Handle the parsed command and execute the appropriate action."""
    # Create a shared task list instance (in-memory only)
    task_list = TaskList()

    if args.command == "add":
        add_command(task_list, args.title, args.description)
    elif args.command == "list":
        list_command(task_list)
    elif args.command == "complete":
        complete_command(task_list, args.id)
    elif args.command == "delete":
        delete_command(task_list, args.id)
    else:
        print("Error: Please specify a command. Use --help for usage information.")
        return 1

    return 0


def add_command_interactive(task_list: TaskList, title: str, description: str = ""):
    """Handle the add command for interactive mode."""
    item = task_list.add_item(title, description)
    print(f"Added: {item}")


def list_command_interactive(task_list: TaskList):
    """Handle the list command for interactive mode."""
    items = task_list.list_items()
    if not items:
        print("No tasks found.")
    else:
        print("Task List:")
        for item in items:
            print(f"  {item}")


def complete_command_interactive(task_list: TaskList, item_id: int):
    """Handle the complete command for interactive mode."""
    success = task_list.complete_item(item_id)
    if success:
        item = task_list.get_item(item_id)
        if item:
            print(f"Completed: {item}")
    else:
        print(f"Error: Task with ID {item_id} not found.")


def delete_command_interactive(task_list: TaskList, item_id: int):
    """Handle the delete command for interactive mode."""
    success = task_list.delete_item(item_id)
    if success:
        print(f"Deleted task with ID {item_id}.")
    else:
        print(f"Error: Task with ID {item_id} not found.")


def mark_command_interactive(task_list: TaskList, item_id: int, status: str):
    """Handle the mark command for interactive mode."""
    if status.lower() == "complete":
        success = task_list.mark_as_complete(item_id)
        if success:
            item = task_list.get_item(item_id)
            print(f"Marked as complete: {item}")
        else:
            print(f"Error: Failed to mark task with ID {item_id} as complete.")
    elif status.lower() == "incomplete":
        success = task_list.mark_as_incomplete(item_id)
        if success:
            item = task_list.get_item(item_id)
            print(f"Marked as incomplete: {item}")
        else:
            print(f"Error: Failed to mark task with ID {item_id} as incomplete.")
    else:
        print(f"Error: Invalid status '{status}'. Use 'complete' or 'incomplete'.")