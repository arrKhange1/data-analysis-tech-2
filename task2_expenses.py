#!/usr/bin/env python3
# задача 2 — уравнять расходы минимальным числом переводов

import sys
from decimal import Decimal, ROUND_HALF_UP


def money(x):
    return Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main():
    lines = sys.stdin.read().strip().splitlines()
    names = lines[0].split()
    n = int(lines[1])

    spent = {name: Decimal("0") for name in names}
    for i in range(n):
        who, amount = lines[2 + i].split()
        spent[who] += Decimal(amount)

    total = sum(spent.values(), Decimal("0"))
    fair_raw = total / len(names)
    fair = {name: money(fair_raw) for name in names}

    # из-за округления сумма fair может чуть отличаться от total
    diff = total - sum(fair.values(), Decimal("0"))
    order = sorted(names, key=lambda nm: (-spent[nm], nm))
    i = 0
    step = Decimal("0.01") if diff > 0 else Decimal("-0.01")
    while diff != 0:
        fair[order[i % len(names)]] += step
        diff -= step
        i += 1

    balance = {name: money(spent[name] - fair[name]) for name in names}

    debtors = [[name, -bal] for name, bal in balance.items() if bal < 0]
    creditors = [[name, bal] for name, bal in balance.items() if bal > 0]
    debtors.sort(key=lambda x: (-x[1], x[0]))
    creditors.sort(key=lambda x: (-x[1], x[0]))

    transfers = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        d_name, d_amt = debtors[i]
        c_name, c_amt = creditors[j]
        pay = min(d_amt, c_amt)
        transfers.append((d_name, c_name, money(pay)))
        debtors[i][1] -= pay
        creditors[j][1] -= pay
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1

    print(len(transfers))
    for a, b, amount in transfers:
        print(f"{a} {b} {amount:.2f}")


if __name__ == "__main__":
    main()
