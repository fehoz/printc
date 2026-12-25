#!/usr/bin/env python3
"""printc: cost of printing a document."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: pages, copies, cost_per_page."""
    return round(a*b*c,2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: printc.py pages copies cost_per_page")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "in your currency")
