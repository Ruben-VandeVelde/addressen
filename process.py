#!/usr/bin/env python3

import csv
from collections import defaultdict
import re
import sys

nr_rgx = re.compile(r"^[\s0-9A-Z;-]*$")
rgx = re.compile(r"^\s*([0-9]+)([A-Z]+)\s*$")

def interpolate(street, fr, to):
    try:
        f = int(fr)
        t = int(to)
        for x in range(f, t + 1):
            yield str(x)
    except ValueError:
        frparsed = rgx.match(fr)
        toparsed = rgx.match(to)
        if not frparsed or not toparsed:
            print(f"Can't interpolate {street} {fr}-{to}")
            return
        fn, fl = frparsed.groups()
        tn, tl = toparsed.groups()
        if fn != tn:
            print(f"Can't interpolate {street} {fr}-{to}")
            return
        for suffix in [chr(i) for i in range(ord(fl), ord(tl) + 1)]:
            yield fn + suffix

def housenumbers(street, nr, unit):
    if not nr_rgx.match(nr):
        raise Exception(f"nr {nr} does not match regex")
    if unit:
        if ";" in nr or "-" in nr:
            raise Exception(f"unit presnet and nr {nr} contains multiple values")
        else:
            yield nr + unit
        return
    nrs = nr.split(";")
    for n in nrs:
        nrs2 = n.split("-")
        if len(nrs2) == 1:
            yield nrs2[0]
        elif len(nrs2) == 2:
            yield from interpolate(street, *nrs2)
        else:
            raise Exception(f"too many values when splitting on '-': {n}")


def readosm(osm: str, addresses: defaultdict[str, set[str]]):
    with open(osm, newline='') as csvfile:
        reader = csv.DictReader(csvfile, delimiter='\t')
        for row in reader:
            try:
                street = (row["addr:street_official"] or row["addr:street"]).lower()
                nr = row["addr:housenumber"]
                unit = row["addr:unit"]
                addresses[street].update(housenumbers(street, nr, unit))
            except Exception as e:
                print(f"ERROR {row}")
                continue

def main(crab: str, osm: str):
    addresses: defaultdict[str, set[str]] = defaultdict(set)
    readosm(osm, addresses)
    with open(crab) as csvfile:
        reader = csv.DictReader(csvfile, delimiter=',')
        for row in reader:
            status = row["status"]
            if status != "InGebruik":
                continue
            street = row["straatnm"]
            nr = row["huisnr"]
            if nr not in addresses[street.lower()]:
                print(f"{street} {nr}")

if __name__ == "__main__":
    main(*sys.argv[1:])
