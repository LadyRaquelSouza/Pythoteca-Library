#!/usr/bin/env python3
"""Candidate semantic boundaries for reviewed editorial Markdown, not a runtime parser.

Offsets are half-open UTF-8 byte ranges into exact source bytes.
No content is executed, changed, rendered, or published.
"""
import argparse
import json
import re
import sys

from inventory_editorial import ROOT, EXPECTED, BASELINE, FENCE, inspect, inventory, compare, read_regular

ACT = re.compile(r"^#{2,4} ([A-F][0-9]+)\. (.+)$")
SECTION = re.compile(r"^## ")
DELIVERY = re.compile(r"^## ([0-9]+)\. Entrega ([1-4])(?:\b|$)")
HINT = re.compile(r"(?:^|[ \t])(Pista:)")
SOLUTION = re.compile(r"^(Solução(?: de referência| possível)?:)")


def spans(source, data):
    row = inspect(source, data)
    text = data.decode("utf-8")
    lines = []
    offset = 0
    fence = None
    for raw in text.splitlines(keepends=True):
        body = raw.rstrip("\r\n")
        end = offset + len(raw.encode("utf-8"))
        match = FENCE.fullmatch(body)
        outside = fence is None and match is None
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
        lines.append((offset, end, body, outside))
        offset = end
    activities, deliveries = [], []
    active = None
    delivery = None

    def nonempty(start, end, label):
        if start >= end or not data[start:end].decode("utf-8").strip():
            raise ValueError(f"{source}: empty {label}")
        return [start, end]

    def finish_activity(end):
        nonlocal active
        if active is None:
            return
        ident, start, body_start, hints, solutions = active
        if len(hints) != 1 or len(solutions) != 1:
            raise ValueError(f"{source} {ident}: ambiguous/missing markers")
        h, h_end, inline = hints[0]
        s, s_end, label = solutions[0]
        if not body_start <= h < h_end <= s < s_end <= end:
            raise ValueError(f"{source} {ident}: marker order")
        activity = {
            "editorial_label": ident, "source_span": [start, end],
            "heading_span": [start, body_start],
            "prompt_span": nonempty(body_start, h, f"{ident} prompt"),
            "hint_marker_span": [h, h_end],
            "hint_span": nonempty(h_end, s, f"{ident} hint"),
            "solution_marker_span": [s, s_end],
            "solution_span": nonempty(s_end, end, f"{ident} solution"),
            "hint_inline": inline, "solution_label": label,
        }
        keys = ("heading_span", "prompt_span", "hint_marker_span",
                "hint_span", "solution_marker_span", "solution_span")
        if b"".join(data[slice(*activity[key])] for key in keys) != data[start:end]:
            raise ValueError(f"{source} {ident}: loss of source bytes")
        activities.append(activity)
        active = None

    def finish_delivery(end):
        nonlocal delivery
        if delivery is not None:
            chapter, number, start = delivery
            deliveries.append({"chapter": chapter, "delivery": number,
                               "source_span": nonempty(start, end, "delivery")})
            delivery = None

    for start, end, body, outside in lines:
        if not outside:
            continue
        a = ACT.fullmatch(body)
        if a:
            finish_activity(start)
            active = (a[1], start, end, [], [])
            continue
        if SECTION.match(body):
            finish_activity(start)
            finish_delivery(start)
            d = DELIVERY.match(body)
            if d and source.endswith("-F.md"):
                delivery = (int(d[1]), int(d[2]), start)
            continue
        if active is not None:
            for m in HINT.finditer(body):
                h = start + len(body[:m.start(1)].encode("utf-8"))
                active[3].append((h, h + len(m[1].encode("utf-8")), m.start(1) != 0))
            for m in SOLUTION.finditer(body):
                s = start + len(body[:m.start(1)].encode("utf-8"))
                active[4].append((s, s + len(m[1].encode("utf-8")), m[1]))
    finish_activity(len(data))
    finish_delivery(len(data))
    if len(activities) != row["numbered_activities"]:
        raise ValueError(f"{source}: activity count mismatch")
    if source.endswith("-F.md"):
        numbers = [d["delivery"] for d in deliveries]
        if numbers != sorted(numbers) or set(numbers) != {1, 2, 3, 4}:
            raise ValueError(f"{source}: unexpected delivery sequence")
    return {"source": source, "git_blob": row["git_blob"],
            "activities": activities, "delivery_sections": deliveries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="verify corpus and print summary instead of candidate byte spans")
    args = parser.parse_args()
    try:
        baseline = json.loads(read_regular(ROOT, BASELINE).decode("utf-8"))
        rows = inventory(ROOT)
        if compare(rows, baseline):
            raise ValueError("inventory differs from reviewed baseline")
        results = [spans(path, read_regular(ROOT, path)) for path in EXPECTED]
        if any(a["git_blob"] != b["git_blob"] for a, b in zip(results, rows)):
            raise ValueError("source changed during inspection")
        acts = [a for r in results for a in r["activities"]]
        delivery = [d for r in results for d in r["delivery_sections"]]
        summary = {"units": len(results), "activities": len(acts),
                   "inline_hints": sum(a["hint_inline"] for a in acts),
                   "solution_labels": {label: sum(a["solution_label"] == label for a in acts)
                                       for label in ("Solução:", "Solução de referência:", "Solução possível:")},
                   "projects": sum(bool(r["delivery_sections"]) for r in results),
                   "delivery_sections": len(delivery)}
        expected = {"units": 84, "activities": 979, "inline_hints": 23,
                    "solution_labels": {"Solução:": 974, "Solução de referência:": 4,
                                        "Solução possível:": 1},
                    "projects": 14, "delivery_sections": 58}
        if summary != expected:
            raise ValueError(f"candidate boundary inventory differs: {summary}")
        if args.check:
            print("EDITORIAL_BOUNDARIES_OK", json.dumps(summary, ensure_ascii=False, sort_keys=True))
        else:
            print(json.dumps({"purpose": "candidate byte spans, not runtime schema",
                              "summary": summary, "units": results}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Editorial boundaries: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
