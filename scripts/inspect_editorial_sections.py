#!/usr/bin/env python3
"""Inventory exact top-level editorial sections, not a distribution schema."""
import argparse
import json
import re
import sys
from inventory_editorial import ROOT, EXPECTED, BASELINE, FENCE, inspect, inventory, compare, read_regular
from inspect_editorial_boundaries import spans

CHAPTER = re.compile(r"^## ([0-9]+)\. (.+)$")
MODULE_LINK = re.compile(r"\]\(\.\./\.\./modules/aula([0-9]{2,4})\.json\)")
SPECIAL = {"Problema condutor": "problem", "Objetivos": "objectives",
           "Registro editorial": "editorial_record"}


def sections(source, data):
    row = inspect(source, data)
    boundaries = spans(source, data)
    headings = []
    offset = 0
    fence = None
    for raw in data.decode("utf-8").splitlines(keepends=True):
        line = raw.rstrip("\r\n")
        end = offset + len(raw.encode("utf-8"))
        match = FENCE.fullmatch(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
        elif line.startswith("# "):
            headings.append((offset, end, "title", None, line[2:]))
        elif line.startswith("## "):
            chapter = CHAPTER.fullmatch(line)
            if chapter:
                headings.append((offset, end, "chapter", int(chapter[1]), chapter[2]))
            elif line[3:] in SPECIAL:
                headings.append((offset, end, SPECIAL[line[3:]], None, line[3:]))
            else:
                raise ValueError(f"{source}: unrecognized top-level section")
        offset = end
    if not headings or headings[0][0] != 0 or headings[0][2] != "title":
        raise ValueError(f"{source}: missing initial title")
    if sum(h[2] == "title" for h in headings) != 1:
        raise ValueError(f"{source}: multiple titles")
    if headings[-1][2] != "editorial_record":
        raise ValueError(f"{source}: missing terminal editorial record")
    for kind in SPECIAL.values():
        if sum(h[2] == kind for h in headings) > 1:
            raise ValueError(f"{source}: duplicate {kind}")
    result = []
    for i, (start, body, kind, number, title) in enumerate(headings):
        end = headings[i+1][0] if i+1 < len(headings) else len(data)
        if not data[body:end].decode("utf-8").strip():
            raise ValueError(f"{source}: empty {kind}")
        result.append({"kind": "front_matter" if kind == "title" else kind,
                       "number": number, "title": title,
                       "source_span": [start, end], "heading_span": [start, body],
                       "body_span": [body, end]})
    if b"".join(data[slice(*r["source_span"])] for r in result) != data:
        raise ValueError(f"{source}: section reconstruction failed")
    chapters = [r for r in result if r["kind"] == "chapter"]
    if len(chapters) != row["chapters"]:
        raise ValueError(f"{source}: chapter count mismatch")
    for activity in boundaries["activities"]:
        a, b = activity["source_span"]
        owners = [r for r in chapters if r["body_span"][0] <= a < b <= r["body_span"][1]]
        if len(owners) != 1:
            raise ValueError(f"{source}: activity outside unique chapter")
        activity["chapter"] = owners[0]["number"]
    # Explicit links in the editorial record are source citations, not prerequisites.
    record = data[slice(*result[-1]["body_span"])].decode("utf-8")
    linked = sorted(set(MODULE_LINK.findall(record)))
    return {"source": source, "git_blob": row["git_blob"], "sections": result,
            "activities": boundaries["activities"],
            "delivery_sections": boundaries["delivery_sections"],
            "explicit_record_module_links": linked}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        baseline = json.loads(read_regular(ROOT, BASELINE).decode("utf-8"))
        rows = inventory(ROOT)
        if compare(rows, baseline):
            raise ValueError("inventory differs from reviewed baseline")
        results = [sections(path, read_regular(ROOT, path)) for path in EXPECTED]
        if any(a["git_blob"] != b["git_blob"] for a, b in zip(results, rows)):
            raise ValueError("source changed during inspection")
        all_sections = [s for r in results for s in r["sections"]]
        counts = {kind: sum(s["kind"] == kind for s in all_sections)
                  for kind in ("front_matter", "problem", "objectives", "chapter", "editorial_record")}
        summary = {"units": len(results), "sections": counts,
                   "activities_with_chapter": sum(len(r["activities"]) for r in results),
                   "delivery_sections": sum(len(r["delivery_sections"]) for r in results),
                   "units_with_explicit_record_module_links": sum(bool(r["explicit_record_module_links"]) for r in results)}
        if (summary["units"] != 84 or counts["front_matter"] != 84
                or counts["chapter"] != 670 or counts["editorial_record"] != 84
                or summary["activities_with_chapter"] != 979 or summary["delivery_sections"] != 58):
            raise ValueError(f"section inventory differs: {summary}")
        if args.check:
            print("EDITORIAL_SECTIONS_OK", json.dumps(summary, ensure_ascii=False, sort_keys=True))
        else:
            print(json.dumps({"purpose": "candidate editorial byte ranges, not runtime schema",
                              "summary": summary, "units": results}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Editorial sections: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
