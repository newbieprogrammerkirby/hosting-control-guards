import sys

if len(sys.argv) < 2:
    print("No command provided")
    sys.exit(1)

command = sys.argv[1]

if command == "status":
    print("hosting guard alive")
else:
    print("Unknown command")
