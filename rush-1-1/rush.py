import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        if x == 1:
            print("o")
        else:
            print("o" + "-" * (x - 2) + "o")
        return

    if x == 1:
        for _ in range(y):
            print("o" if _ == 0 or _ == y - 1 else "|")
        return

    top_bottom = "o" + "-" * (x - 2) + "o"
    middle = "|" + " " * (x - 2) + "|"

    print(top_bottom)
    for _ in range(y - 2):
        print(middle)
    print(top_bottom)
