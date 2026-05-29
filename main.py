import sys
from repository import init_repo
from objects import add_file


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <command>")
        return

    command = sys.argv[1]

    if command == "init":
        init_repo()

    elif command == "add":

        if len(sys.argv) < 3:
            print("Usage: python main.py add <file>")
            return

        add_file(sys.argv[2])

    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()