import os
import shutil
import subprocess
import sys
from pathlib import Path


def display_help():
    """Displays the help message for the CLI"""
    print("Usage: cliche [command]")
    print("\nCommands:")
    print("     init  Create a new project")
    print("     run   Run the project")
    print("     help  View this help message")


def init_project(name):
    os.makedirs(name, exist_ok=True)
    template_path = Path(__file__).parent / "template.py"
    shutil.copy(template_path, Path(name) / "main.py")
    os.chdir(name)


def run_project(name):
    subprocess.run([sys.executable, f"{name}/main.py"], check=False)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        display_help()
    else:
        command = sys.argv[1]
        if command == "init":
            if len(sys.argv) > 2:
                init_project(sys.argv[2])
            else:
                print("Error: Missing project name.")

        elif command == "run":
            if len(sys.argv) > 2:
                run_project(sys.argv[2])
            else:
                print("Error: Missing project name.")
        elif command == "help":
            display_help()
        else:
            print(f"Error: Unknown command '{command}'.")
            display_help()
