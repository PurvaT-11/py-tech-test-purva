# Draws a box using o for corners, - for top/bottom edges, | for sides
# Single row/col naturally collapses into the minimal valid border representation
# TC: O(x*y) — visit every cell once | SC: O(x) — one row string at a time

import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""

        for col in range(x):

            #handling corners corners
            if (
                (row == 0 and col == 0)
                or (row == 0 and col == x - 1)
                or (row == y - 1 and col == 0)
                or (row == y - 1 and col == x - 1)
            ):
                line += "o"

            # top and bottom borders
            elif row == 0 or row == y - 1:
                line += "-"

            # left/right borders
            elif col == 0 or col == x - 1:
                line += "|"

            # inside
            else:
                line += " "

        print(line)