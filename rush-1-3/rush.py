# Draws a box where top corners = A, bottom corners = C, everything else on border = B
# Single row/col gets all B since top/bottom collapse into one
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
                line += "B"

            # top corners
            elif row == 0 and (col == 0 or col == x - 1):
                line += "A"

            # bottom corners
            elif row == y - 1 and (col == 0 or col == x - 1):
                line += "C"

            # borders
            elif (
                row == 0
                or row == y - 1
                or col == 0
                or col == x - 1
            ):
                line += "B"

            # inside
            else:
                line += " "

        print(line)