# entbit

Clock page CLK2612260330A, published 2026-12-26 03:30 UTC.

Adding a few more characters usually buys more than adding another row of symbols.

This folder holds `entbit`, a short script for the entropy of a random password in bits, with no packages to install.

## The whole file

`entbit.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""entbit: entropy of a random password in bits."""
import sys
from math import log2


def calc(length, alphabet_size):
    """entbit takes length, alphabet_size."""
    return round(length*log2(alphabet_size), 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: entbit.py length alphabet_size")
    entbit_in = [float(x) for x in sys.argv[1:]]
    print(calc(*entbit_in), "bits of entropy")
```
## From Python

The function behind `entbit` can be called directly:

```python
>>> from entbit import calc
>>> calc(16.0, 10.0)
53.2
```

## Quick start

For example, `entbit` can be called so:

```sh
python3 entbit.py 16 10
```

What `entbit` writes back:

```
53.2 bits of entropy
```

Supply length, alphabet_size as bare numbers, units left off.

## Sample calls

Raw command line history for `entbit`.

```console
$ python3 entbit.py 8 10
26.6 bits of entropy
$ python3 entbit.py 8 26
37.6 bits of entropy
$ python3 entbit.py 8 36
41.4 bits of entropy
$ python3 entbit.py 8 62
47.6 bits of entropy
$ python3 entbit.py 8 94
52.4 bits of entropy
$ python3 entbit.py 10 10
33.2 bits of entropy
$ python3 entbit.py 10 26
47.0 bits of entropy
$ python3 entbit.py 10 36
51.7 bits of entropy
$ python3 entbit.py 10 62
59.5 bits of entropy
$ python3 entbit.py 10 94
65.5 bits of entropy
$ python3 entbit.py 12 10
39.9 bits of entropy
$ python3 entbit.py 12 26
56.4 bits of entropy
$ python3 entbit.py 12 36
62.0 bits of entropy
$ python3 entbit.py 12 62
71.5 bits of entropy
$ python3 entbit.py 12 94
78.7 bits of entropy
$ python3 entbit.py 16 10
53.2 bits of entropy
$ python3 entbit.py 16 26
75.2 bits of entropy
$ python3 entbit.py 16 36
82.7 bits of entropy
$ python3 entbit.py 16 62
95.3 bits of entropy
$ python3 entbit.py 16 94
104.9 bits of entropy
$ python3 entbit.py 20 10
66.4 bits of entropy
$ python3 entbit.py 20 26
94.0 bits of entropy
$ python3 entbit.py 20 36
103.4 bits of entropy
$ python3 entbit.py 20 62
119.1 bits of entropy
$ python3 entbit.py 20 94
131.1 bits of entropy
$ python3 entbit.py 24 10
79.7 bits of entropy
$ python3 entbit.py 24 26
112.8 bits of entropy
$ python3 entbit.py 24 36
124.1 bits of entropy
$ python3 entbit.py 24 62
142.9 bits of entropy
$ python3 entbit.py 24 94
157.3 bits of entropy
```

## Worked values

Common cases, all generated with `entbit`.

| length | alphabet_size | entbit says |
|---|---|---|
| 8 | 10 | 26.6 bits of entropy |
| 8 | 26 | 37.6 bits of entropy |
| 8 | 36 | 41.4 bits of entropy |
| 8 | 62 | 47.6 bits of entropy |
| 8 | 94 | 52.4 bits of entropy |
| 10 | 10 | 33.2 bits of entropy |
| 10 | 26 | 47.0 bits of entropy |
| 10 | 36 | 51.7 bits of entropy |
| 10 | 62 | 59.5 bits of entropy |
| 10 | 94 | 65.5 bits of entropy |
| 12 | 10 | 39.9 bits of entropy |
| 12 | 26 | 56.4 bits of entropy |
| 12 | 36 | 62.0 bits of entropy |
| 12 | 62 | 71.5 bits of entropy |
| 12 | 94 | 78.7 bits of entropy |
| 16 | 10 | 53.2 bits of entropy |
| 16 | 26 | 75.2 bits of entropy |
| 16 | 36 | 82.7 bits of entropy |
| 16 | 62 | 95.3 bits of entropy |
| 16 | 94 | 104.9 bits of entropy |
| 20 | 10 | 66.4 bits of entropy |
| 20 | 26 | 94.0 bits of entropy |
| 20 | 36 | 103.4 bits of entropy |
| 20 | 62 | 119.1 bits of entropy |
| 20 | 94 | 131.1 bits of entropy |
| 24 | 10 | 79.7 bits of entropy |
| 24 | 26 | 112.8 bits of entropy |
| 24 | 36 | 124.1 bits of entropy |
| 24 | 62 | 142.9 bits of entropy |
| 24 | 94 | 157.3 bits of entropy |

## About the numbers

The figure holds only for characters picked uniformly at random. Words and dates chosen by a person are much weaker.

## Errors

Run offline, run anywhere: `entbit` keeps no state. Only the count of arguments is checked before conversion, so odd values give odd answers.

