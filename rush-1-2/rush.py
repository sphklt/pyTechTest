import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        print("*" * x)
        return

    if x == 1:
        for _ in range(y):
            print("*")
        return

    top = "/" + "*" * (x - 2) + "\\"
    middle = "*" + " " * (x - 2) + "*"
    bottom = "\\" + "*" * (x - 2) + "/"

    print(top)
    for _ in range(y - 2):
        print(middle)
    print(bottom)
