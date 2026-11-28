#!/usr/bin/env python3
# задача 1 — выбросы по IQR

import sys


def median(vals):
    n = len(vals)
    mid = n // 2
    if n % 2 == 1:
        return vals[mid]
    return (vals[mid - 1] + vals[mid]) / 2


def quartiles(values):
    xs = sorted(values)
    n = len(xs)
    q2 = median(xs)

    if n % 2 == 1:
        lower = xs[: n // 2]
        upper = xs[n // 2 + 1 :]
    else:
        lower = xs[: n // 2]
        upper = xs[n // 2 :]

    return median(lower), q2, median(upper)


def main():
    lines = sys.stdin.read().strip().splitlines()
    n = int(lines[0])
    values = [float(lines[i + 1]) for i in range(n)]

    q1, _, q3 = quartiles(values)
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr

    bad = sum(1 for x in values if x < low or x > high)
    print(bad)


if __name__ == "__main__":
    main()
