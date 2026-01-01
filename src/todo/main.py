#!/usr/bin/env python3
"""
Main entry point for the in-memory task marking CLI application.
Note: Data is stored only in memory and does not persist between executions.
"""

import sys
from .models import TaskList
from .menu import MarkMenuSystem


def command_line_main():
    """Main entry point for the command-line interface."""
    from .cli import create_parser, handle_command

    parser = create_parser()
    args = parser.parse_args()

    # Handle the command and return the exit code
    return handle_command(args)


def marking_main():
    """Main entry point for the interactive task marking menu interface."""
    # Create a single TaskList instance that persists for the session
    task_list = TaskList()

    # Create and run the marking menu system
    menu = MarkMenuSystem(task_list)

    print("Welcome to the Interactive Todo Application!")

    while menu.running:
        try:
            menu.display_menu()
            choice = menu.get_user_choice()

            if choice is not None:
                menu.execute_choice(choice)

                # Pause briefly before showing menu again
                if menu.running:  # Only pause if not exiting
                    input("\nPress Enter to continue...")
            else:
                # Invalid choice, just continue the loop
                input("\nPress Enter to try again...")

        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Exiting...")
            break
        except EOFError:
            print("\n\nEnd of input. Exiting...")
            break

    return 0


def main():
    """Main entry point - can run either CLI or interactive marking mode."""
    # Check if arguments were provided
    if len(sys.argv) > 1:
        # If arguments provided, use command-line interface
        return command_line_main()
    else:
        # If no arguments, use interactive marking mode
        return marking_main()


if __name__ == "__main__":
    sys.exit(main())