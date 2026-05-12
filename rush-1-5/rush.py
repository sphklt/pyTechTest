import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        print("B" * x)
        return

    if x == 1:
        for _ in range(y):
            print("B")
        return

    top = "A" + "B" * (x - 2) + "C"
    middle = "B" + " " * (x - 2) + "B"
    bottom = "C" + "B" * (x - 2) + "A"

    print(top)
    for _ in range(y - 2):
        print(middle)
    print(bottom)
