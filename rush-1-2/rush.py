# Draws a box using / \ for corners, * for all borders, space inside
# Single row/col gets all * since there's no corner distinction possible
# TC: O(x*y) — visit every cell once | SC: O(x) — one row string at a time
import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""

        for col in range(x):

            # single row OR single column
            if x == 1 or y == 1:
                line += "*"

            # top-left should be /
            elif row == 0 and col == 0:
                line += "/"

            # top-right
            elif row == 0 and col == x - 1:
                line += "\\"

            # bottom-left
            elif row == y - 1 and col == 0:
                line += "\\"

            # bottom-right should be /
            elif row == y - 1 and col == x - 1:
                line += "/"

            # borders should be *
            elif (
                row == 0
                or row == y - 1
                or col == 0
                or col == x - 1
            ):
                line += "*"

            else:
                line += " "

        print(line)