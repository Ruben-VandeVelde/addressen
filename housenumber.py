#! /bin/env python3
import csv
from collections import defaultdict
import re
import sys

def key(n: str) -> "tuple[str, str|None]":
    # print(n)
    match = re.match(r"(\d+)([A-Z]?)", n)
    if match is None:
        print(f"Error parsing {n}")
        return (n, None)
    # print(match)
    # print(match.groups())
    return match.groups()

def combine_same_number(nr: str, suffixes: "list[str]") -> "list[str]":
    s = []
    if "" in suffixes:
        s += [nr]
        suffixes = [sfx for sfx in suffixes if sfx != ""]
    if not suffixes:
        return s
    suffixes.sort()
    print(suffixes)
    i = 0
    while i < len(suffixes):
        start = suffixes[i]
        end = None
        while i < len(suffixes):
            if i + 1 < len(suffixes) and ord(suffixes[i]) + 1 == ord(suffixes[i + 1]):
                end = suffixes[i + 1]
                print(f"end = {end} (= suffixes[{i+1}]) (suffixes={suffixes})")
                i += 1
            else:
                break
        s.append(f"{nr}{start}-{nr}{end}" if end else f"{nr}{start}")
        i += 1
    return s

def combine_numbers(m: dict) -> str:
    s = []
    for k, v in sorted(m.items(), key=lambda kv: int(kv[0])):
        s.extend(combine_same_number(k, v))
    print(f"{len(s)} addresses:")
    return ";".join(s)

def main(numberstr: str) -> str:
    numbers = numberstr.split(";")
    m = {}
    for n in numbers:
        nr, suffix = key(n)
        m.setdefault(nr, []).append(suffix)
    print(m)
    return combine_numbers(m)
    # return ";".join(
    #     sorted(
    #         numbers,
    #         key=key
    #     )
    # )

def main2(path: str):
    streets = defaultdict(dict)
    with open(path) as csvfile:
        reader = csv.DictReader(csvfile, delimiter=',')
        for row in reader:
            status = row["status"]
            if status != "InGebruik":
                continue
            street = row["straatnm"]
            numbers = streets[street]
            nr, suffix = key(row["huisnr"])
            numbers.setdefault(nr, []).append(suffix)
    for street, numbers in streets.items():
        print(f"""\
addr:street={street}
addr:housenumber={combine_numbers(numbers)}
""")

if __name__ == '__main__':
    # print(main(sys.argv[1]))
    main2(sys.argv[1])
