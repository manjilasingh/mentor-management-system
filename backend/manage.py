#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


# Define a set of dangerous management commands
DENIED_COMMANDS = {
    "flush", "sqlflush", "dbshell", "shell -c", "migrate --fake", 
    "migrate --fake-initial", "runserver --insecure", "createsuperuser --noinput",
    "collectstatic --clear", "test"
}

def main():
    """Run administrative tasks securely."""
    # Force the correct settings module, ignoring external environment variables
    os.environ["DJANGO_SETTINGS_MODULE"] = "myproject.settings"

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # Check if an unauthorized command is being executed
    if len(sys.argv) > 1:
        command = " ".join(sys.argv[1:])  # Capture full command with arguments

        if any(cmd in command for cmd in DENIED_COMMANDS):
            print(f"Security Alert: Command '{command}' is not allowed.")
            sys.exit(1)

        # Prevent overriding settings via --settings=
        if any(arg.startswith("--settings=") for arg in sys.argv):
            print("Error: Overriding Django settings via --settings= is not allowed.")
            sys.exit(1)
        
        # Prevent execution of arbitrary code via shell -c
        if command == "shell" and any(arg.startswith('-c') for arg in sys.argv):
            print("Execution of arbitrary code via shell command is not allowed.")
            sys.exit(1)

    # Execute the command
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
