#!/usr/bin/env python3
"""Read-only structural inventory of the reviewed multidisciplinary corpus.

This is deliberately not a Markdown parser, converter or publication manifest.
Only the known editorial files are accepted; no code fences are executed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import sys

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "docs/editorial/integracao/inventario-unidades.json"
STEMS = (
    "bit-a-imagem", "regra-ao-dado", "algoritmo-execucao",
    "dado-documento", "diagnostico", "caractere-arquivo",
    "numeros-exatos", "logica-circuitos", "decisao-evento",
    "modelo-objetos", "dado-persistente", "interfaces",
    "entrega-reproduzivel", "biblioteca",
)
EXPECTED = tuple(f"docs/editorial/multidisciplinas-{stem}-{unit}.md"
                 for stem in STEMS for unit in "ABCDEF")
FIELDS = ("bytes", "chapters", "numbered_activities", "fenced_blocks",
          "pipe_prefixed_lines")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
CHAPTER = re.compile(r"^#{2,3} ([0-9]+)\.")
ACTIVITY = re.compile(r"^#{2,4} ([A-F])([0-9]+)\.")
MAX_BYTES = 1024 * 1024


def inspect(source, data):
    """Inspect exact UTF-8 bytes. Reject ambiguous or malformed fence boundaries."""
    text = data.decode("utf-8", errors="strict")
    if text.startswith("\ufeff") or "\x00" in text:
        raise ValueError("BOM or NUL")
    unit = source[-4]
    chapters, activities = [], []
    blocks = tables = 0
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.fullmatch(line)
        if fence:
            if match:
                marks, tail = match.groups()
                if marks[0] == fence[0] and len(marks) >= len(fence) and not tail.strip():
                    fence = None
            continue
        if match:
            marks, tail = match.groups()
            if marks[0] == chr(96) and chr(96) in tail:
                raise ValueError(f"ambiguous fence at line {number}")
            fence = marks
            blocks += 1
            continue
        if line.startswith("|"):
            tables += 1
        m = CHAPTER.match(line)
        if m:
            chapters.append(int(m[1]))
        m = ACTIVITY.match(line)
        if m:
            if m[1] != unit:
                raise ValueError(f"wrong activity unit at line {number}")
            activities.append(int(m[2]))
    if fence:
        raise ValueError("unclosed fence")
    for label, values in (("chapter", chapters), ("activity", activities)):
        if values != list(range(1, len(values) + 1)):
            raise ValueError(f"nonsequential {label} numbering")
    if not chapters:
        raise ValueError("no numbered chapters")
    return {
        "source": source,
        "git_blob": hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data,
                                 usedforsecurity=False).hexdigest(),
        "bytes": len(data), "chapters": len(chapters),
        "numbered_activities": len(activities), "fenced_blocks": blocks,
        "pipe_prefixed_lines": tables,
    }


def read_regular(root, source):
    path = root
    for part in Path(source).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("symlink in source path")
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("not a regular file")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("editorial file exceeds inspection limit")
    return data


def inventory(root):
    folder = root / "docs/editorial"
    if folder.is_symlink() or folder.parent.is_symlink():
        raise ValueError("symlink in editorial directory")
    actual = {p.relative_to(root).as_posix()
              for p in folder.glob("multidisciplinas-*.md")
              if re.search(r"-[A-Z]\.md$", p.name)}
    if actual != set(EXPECTED):
        raise ValueError(f"corpus mismatch: {len(set(EXPECTED)-actual)} missing, "
                         f"{len(actual-set(EXPECTED))} unexpected")
    rows = []
    for source in EXPECTED:
        try:
            rows.append(inspect(source, read_regular(root, source)))
        except (OSError, ValueError) as exc:
            raise ValueError(f"{source}: {exc}") from exc
    return rows


def compare(rows, baseline):
    expected = baseline["units"]
    if not isinstance(expected, list) or len(expected) != len(EXPECTED):
        raise ValueError("invalid baseline inventory length")
    if [r["source"] for r in expected] != list(EXPECTED):
        raise ValueError("invalid baseline paths or order")
    differences = []
    for current, old in zip(rows, expected):
        for key in ("git_blob", *FIELDS):
            if current[key] != old[key]:
                differences.append(f"{current['source']}: {key} differs")
    return differences


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="compare current inventory against reviewed baseline")
    args = parser.parse_args(argv)
    try:
        rows = inventory(ROOT)
        if args.check:
            baseline = json.loads(read_regular(ROOT, BASELINE).decode("utf-8"))
            differences = compare(rows, baseline)
            if differences:
                for difference in differences:
                    print(difference, file=sys.stderr)
                return 1
            totals = {key: sum(row[key] for row in rows) for key in FIELDS}
            print("EDITORIAL_INVENTORY_OK", len(rows), json.dumps(totals, sort_keys=True))
        else:
            print(json.dumps({"units": rows}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Editorial inventory: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
