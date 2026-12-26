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
