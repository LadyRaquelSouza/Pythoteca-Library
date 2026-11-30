#!/usr/bin/env python3
"""Prepare catalog manifest; sign separately with an offline RSA key."""
import argparse
import hashlib
import json
import re
import struct
from pathlib import Path

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def decode(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique)

def manifest(root, generation):
    if not 1 <= generation <= 2**63 - 1:
        raise ValueError("invalid generation")
    index = (root / "modules/index.json").read_bytes()
    if not 0 < len(index) <= 8 * 1024 * 1024:
        raise ValueError("invalid index size")
    catalog = decode(index)
    if set(catalog) != {"schema_version", "lessons"} or catalog["schema_version"] != 2 or not 1 <= len(catalog["lessons"]) <= 2048:
        raise ValueError("invalid catalog")
    ids = set()
    for item in catalog["lessons"]:
        if set(item) != {"id", "title", "subtitle", "discipline", "sha256", "bytes"}:
            raise ValueError("invalid index fields")
        if type(item["bytes"]) is not int or not 1 <= item["bytes"] <= 4 * 1024 * 1024:
            raise ValueError("invalid lesson size")
        identifier = item["id"]
        if not re.fullmatch(r"aula[0-9]{2,8}", identifier) or identifier in ids:
            raise ValueError("invalid or duplicate lesson ID")
        ids.add(identifier)
        data = (root / "modules" / (identifier + ".json")).read_bytes()
        if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError("lesson digest/size mismatch: " + identifier)
        lesson = decode(data)
        if lesson["schema_version"] != 2 or any(lesson[k] != item[k] for k in ("id", "title", "subtitle", "discipline")):
            raise ValueError("lesson identity mismatch: " + identifier)
    return struct.pack(">8sqI32sQ", b"PYTHCAT2", generation, len(index), hashlib.sha256(index).digest(), 0)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Library checkout")
    parser.add_argument("generation", type=int)
    parser.add_argument("output", type=Path, help="new manifest file; never overwrites")
    args = parser.parse_args()
    data = manifest(args.root, args.generation)
    with args.output.open("xb") as stream:
        stream.write(data)
    print("Manifest SHA-256:", hashlib.sha256(data).hexdigest())

if __name__ == "__main__":
    main()
