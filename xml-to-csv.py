#!/usr/bin/env python3

import os
import subprocess
import sys

def main(i: str):
    print(f"Converting {i}")
    if not i.endswith(".osm"):
        raise Exception(f"Expected file name ending with '.osm', got {i}")
    if not os.path.exists(i):
        raise Exception(f"Did not find file {i}")
    base = i[:-4]
    fn_out = f"{base}.csv"
    args = [
        "osmconvert",
        f"-o={fn_out}",
        "--csv-headline",
        "--out-csv",
        '--csv="@id addr:street addr:street_official addr:housenumber addr:unit"',
        f"{i}",
    ]
    print(" ".join(args))
    # subprocess.check_call(args)
    subprocess.check_call(" ".join(args), shell=True)

if __name__ == "__main__":
    main(*sys.argv[1:])
