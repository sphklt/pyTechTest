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

    top_bottom = "A" + "B" * (x - 2) + "C"
    middle = "B" + " " * (x - 2) + "B"

    print(top_bottom)
    for _ in range(y - 2):
        print(middle)
    print(top_bottom)
