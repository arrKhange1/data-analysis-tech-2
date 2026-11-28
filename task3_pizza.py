#!/usr/bin/env python3
# задача 3 — парсинг грязного файла с заказами пиццы

import re
import sys
from collections import Counter, defaultdict
from datetime import datetime


DATE_RE = re.compile(r"^(\d{1,2})[./](\d{1,2})[./](\d{4})$")


def parse_date(token):
    m = DATE_RE.match(token.strip())
    if not m:
        return None
    d, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
    try:
        dt = datetime(y, mo, d)
    except ValueError:
        return None
    return dt, f"{d:02d}.{mo:02d}.{y}"


def parse_price(token):
    token = token.strip().strip('"').strip("'")
    if re.fullmatch(r"\d+([.,]\d{1,2})?", token):
        return float(token.replace(",", "."))
    return None


def parse_line(line):
    line = line.strip()
    if not line:
        return None

    # ; или запятая сразу после даты — разделители полей
    if ";" in line:
        parts = [p.strip() for p in line.split(";")]
    elif re.match(r"^\d{1,2}[./]\d{1,2}[./]\d{4},", line):
        parts = [p.strip() for p in line.split(",")]
        # название могло содержать цифры, цена тогда последние 2 куска
        if len(parts) > 3 and all(re.fullmatch(r"\d+", t) for t in parts[-2:]):
            parsed = parse_date(parts[0])
            name = ",".join(parts[1:-2]).strip().strip('"')
            if not parsed or not name:
                return None
            dt, raw = parsed
            return (dt, raw, name, float(f"{parts[-2]}.{parts[-1]}"))
    else:
        tokens = line.split()
        if len(tokens) < 3:
            return None
        parsed = parse_date(tokens[0])
        price = parse_price(tokens[-1])
        name = " ".join(tokens[1:-1]).strip().strip('"').strip("'")
        if not parsed or price is None or not name:
            return None
        dt, raw = parsed
        return (dt, raw, name, price)

    if len(parts) != 3:
        return None

    parsed = parse_date(parts[0])
    price = parse_price(parts[2])
    name = parts[1].strip().strip('"').strip("'")
    if not parsed or price is None or not name:
        return None
    dt, raw = parsed
    return (dt, raw, name, price)


def fmt_money(value):
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.2f}"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/pizza_orders.txt"
    with open(path, encoding="utf-8") as f:
        orders = []
        for line in f:
            order = parse_line(line)
            if order:
                orders.append(order)

    counts = Counter(o[2] for o in orders)
    by_date = defaultdict(float)
    for _, raw, _, price in orders:
        by_date[raw] += price

    print("а)")
    for name, cnt in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
        print(f"{name} - {cnt}")

    print("б)")
    for raw, total in sorted(
        by_date.items(), key=lambda x: datetime.strptime(x[0], "%d.%m.%Y")
    ):
        print(f"{raw} {fmt_money(total)}")

    best = max(orders, key=lambda o: (o[3], o[0]))
    print("в)")
    print(f"{best[1]} {best[2]} {fmt_money(best[3])}")

    avg = sum(o[3] for o in orders) / len(orders)
    print("г)")
    print(f"{avg:.2f}")


if __name__ == "__main__":
    main()
