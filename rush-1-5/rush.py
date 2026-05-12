# Draws a box where A marks the / diagonal corners (TL, BR), C marks the \ diagonal (TR, BL)
# Single row/col gets all B since diagonal distinction has no meaning in 1D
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

            # top-left OR bottom-right
            elif (
                (row == 0 and col == 0)
                or (row == y - 1 and col == x - 1)
            ):
                line += "A"

            # top-right OR bottom-left
            elif (
                (row == 0 and col == x - 1)
                or (row == y - 1 and col == 0)
            ):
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