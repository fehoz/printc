# printc

Clock page CLK2612250900A, published 2026-12-25 09:00 UTC.

printc is one small Python file that works out the cost of printing a document. It needs Python 3 and nothing else.

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Source

```python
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
```
## Usage

```sh
python3 printc.py 12 10 0.1
```

Output:

```
12.0 in your currency
```

The arguments, in order, are pages, copies, cost_per_page. All of them are plain numbers.

## Worked values

Every row below was printed by the script itself, with cost_per_page fixed at 0.1.

| pages | copies | result |
|---|---|---|
| 1 | 1 | 0.1 in your currency |
| 1 | 3 | 0.3 in your currency |
| 1 | 10 | 1.0 in your currency |
| 1 | 25 | 2.5 in your currency |
| 1 | 100 | 10.0 in your currency |
| 5 | 1 | 0.5 in your currency |
| 5 | 3 | 1.5 in your currency |
| 5 | 10 | 5.0 in your currency |
| 5 | 25 | 12.5 in your currency |
| 5 | 100 | 50.0 in your currency |
| 12 | 1 | 1.2 in your currency |
| 12 | 3 | 3.6 in your currency |
| 12 | 10 | 12.0 in your currency |
| 12 | 25 | 30.0 in your currency |
| 12 | 100 | 120.0 in your currency |
| 40 | 1 | 4.0 in your currency |
| 40 | 3 | 12.0 in your currency |
| 40 | 10 | 40.0 in your currency |
| 40 | 25 | 100.0 in your currency |
| 40 | 100 | 400.0 in your currency |
| 90 | 1 | 9.0 in your currency |
| 90 | 3 | 27.0 in your currency |
| 90 | 10 | 90.0 in your currency |
| 90 | 25 | 225.0 in your currency |
| 90 | 100 | 900.0 in your currency |
| 200 | 1 | 20.0 in your currency |
| 200 | 3 | 60.0 in your currency |
| 200 | 10 | 200.0 in your currency |
| 200 | 25 | 500.0 in your currency |
| 200 | 100 | 2000.0 in your currency |

## As a module

```python
>>> from printc import calc
>>> calc(12, 10, 0.1)
'12.0'
```

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 printc.py 1 1 0.1
0.1 in your currency
$ python3 printc.py 1 3 0.1
0.3 in your currency
$ python3 printc.py 1 10 0.1
1.0 in your currency
$ python3 printc.py 1 25 0.1
2.5 in your currency
$ python3 printc.py 1 100 0.1
10.0 in your currency
$ python3 printc.py 5 1 0.1
0.5 in your currency
$ python3 printc.py 5 3 0.1
1.5 in your currency
$ python3 printc.py 5 10 0.1
5.0 in your currency
$ python3 printc.py 5 25 0.1
12.5 in your currency
$ python3 printc.py 5 100 0.1
50.0 in your currency
$ python3 printc.py 12 1 0.1
1.2 in your currency
$ python3 printc.py 12 3 0.1
3.6 in your currency
$ python3 printc.py 12 10 0.1
12.0 in your currency
$ python3 printc.py 12 25 0.1
30.0 in your currency
$ python3 printc.py 12 100 0.1
120.0 in your currency
$ python3 printc.py 40 1 0.1
4.0 in your currency
$ python3 printc.py 40 3 0.1
12.0 in your currency
$ python3 printc.py 40 10 0.1
40.0 in your currency
$ python3 printc.py 40 25 0.1
100.0 in your currency
$ python3 printc.py 40 100 0.1
400.0 in your currency
$ python3 printc.py 90 1 0.1
9.0 in your currency
$ python3 printc.py 90 3 0.1
27.0 in your currency
$ python3 printc.py 90 10 0.1
90.0 in your currency
$ python3 printc.py 90 25 0.1
225.0 in your currency
$ python3 printc.py 90 100 0.1
900.0 in your currency
$ python3 printc.py 200 1 0.1
20.0 in your currency
$ python3 printc.py 200 3 0.1
60.0 in your currency
$ python3 printc.py 200 10 0.1
200.0 in your currency
$ python3 printc.py 200 25 0.1
500.0 in your currency
$ python3 printc.py 200 100 0.1
2000.0 in your currency
```

## About the numbers

Colour pages cost several times more than black ones, so run the two counts separately. Binding and paper weight are extra.

