#!/usr/bin/env python3
# задача 4 — кто чаще всех пишет в mbox (строки "From ")

import sys
from collections import Counter

import requests

URL = "https://www.py4e.com/code3/mbox.txt"


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--file":
        path = sys.argv[2]
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    else:
        lines = requests.get(URL, timeout=60).text.splitlines()

    counter = Counter()
    for line in lines:
        if line.startswith("From "):
            parts = line.split()
            if len(parts) >= 2:
                counter[parts[1]] += 1

    email, count = counter.most_common(1)[0]
    print(f"Всего авторов: {len(counter)}")
    print(f"Всего писем (From ): {sum(counter.values())}")
    print(f"Больше всех пишет: {email} ({count})")
    print("\nТоп-5:")
    for addr, cnt in counter.most_common(5):
        print(f"  {addr}: {cnt}")


if __name__ == "__main__":
    main()
