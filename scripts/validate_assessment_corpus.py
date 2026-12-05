"""Validate public synthetic evaluation fixtures, not academic correctness."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 1024 * 1024
MAX_ITEMS = 4096
MODES = {"formal", "mista", "contextual"}
RESULTS = {"correta", "parcial", "incorreta", "inconclusiva", "sem-resposta"}
META = {"schema_version", "purpose", "source_commit", "annotation_status"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def reject_constant(_):
    raise ValueError("nonfinite JSON constant")


def read_bytes(path):
    require(path.is_file() and not path.is_symlink(), "missing or nonregular fixture")
    with path.open("rb") as file:
        raw = file.read(MAX_BYTES + 1)
    require(0 < len(raw) <= MAX_BYTES, "invalid byte size")
    return raw


def check_nesting(text):
    """Bound structural nesting before invoking the version-dependent JSON parser."""
    depth = 0
    quoted = False
    escaped = False
    for ch in text:
        if quoted:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                quoted = False
        elif ch == '"':
            quoted = True
        elif ch in "[{":
            depth += 1
            require(depth <= 32, "JSON nesting limit")
        elif ch in "]}":
            depth -= 1
            require(depth >= 0, "invalid JSON nesting")


def decode(raw):
    require(type(raw) is bytes and 0 < len(raw) <= MAX_BYTES, "invalid byte size")
    try:
        text = raw.decode("utf-8")
        check_nesting(text)
        return json.loads(text, object_pairs_hook=unique_pairs,
                          parse_constant=reject_constant)
    except (UnicodeError, RecursionError) as exc:
        raise ValueError("invalid JSON encoding or nesting") from exc


def fields(obj, keys):
    require(type(obj) is dict and set(obj) == keys, "unexpected object fields")


def string(value, limit, *, empty=False):
    require(type(value) is str and len(value) <= limit, "invalid string")
    require(empty or bool(value.strip()), "blank required string")
    require(not any(0xD800 <= ord(ch) <= 0xDFFF or ch == "\x00" for ch in value),
            "invalid string character")


def matches(value, pattern):
    require(type(value) is str and re.fullmatch(pattern, value) is not None,
            "invalid identifier")


def items(document, key):
    fields(document, META | {key})
    require(type(document["schema_version"]) is int and document["schema_version"] == 1,
            "invalid schema version")
    require(document["purpose"] == "public-development", "invalid purpose")
    require(document["annotation_status"] == "assistant-proposed-not-human-reviewed",
            "invalid annotation status")
    matches(document["source_commit"], r"[0-9a-f]{40}")
    rows = document[key]
    require(type(rows) is list and 0 < len(rows) <= MAX_ITEMS, "invalid item count")
    return rows


def git_blob(raw):
    # Git SHA-1 object identity, not authenticity.
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate(rubrics, cases, expected, load_batch):
    qr = items(rubrics, "questions")
    cr = items(cases, "cases")
    er = items(expected, "expected")
    require(all(rubrics[k] == cases[k] == expected[k] for k in META), "metadata mismatch")
    known = {}
    batches = {}
    for q in qr:
        fields(q, {"question_id", "mode", "rubric_revision", "criteria", "source_batch", "source_blob"})
        qid = q["question_id"]
        matches(qid, r"rev-[0-9]{4,8}")
        require(qid not in known, "duplicate rubric")
        require(type(q["mode"]) is str and q["mode"] in MODES, "invalid mode")
        require(type(q["rubric_revision"]) is int and 1 <= q["rubric_revision"] <= 2147483647,
                "invalid rubric revision")
        string(q["criteria"], 8192)
        batch = q["source_batch"]
        matches(batch, r"lote-[0-9]{3,8}")
        matches(q["source_blob"], r"[0-9a-f]{40}")
        if batch not in batches:
            raw = load_batch(batch)
            doc = decode(raw)
            require(type(doc) is dict and doc.get("batch") == batch and
                    type(doc.get("editorial_version")) is int and doc["editorial_version"] == 1,
                    "invalid source batch")
            require(type(doc.get("exercises")) is list, "invalid source exercises")
            source = {}
            for row in doc["exercises"]:
                require(type(row) is dict, "invalid source exercise")
                matches(row.get("id"), r"rev-[0-9]{4,8}")
                require(row["id"] not in source, "duplicate source id")
                source[row["id"]] = row
            batches[batch] = (git_blob(raw), source)
        digest, source = batches[batch]
        require(digest == q["source_blob"], "source blob mismatch")
        require(qid in source and source[qid].get("format") == "text", "unknown or nontext source")
        known[qid] = q
    observed = {}
    used = set()
    for c in cr:
        fields(c, {"id", "question_id", "response", "adversarial"})
        matches(c["id"], r"rev-[0-9]{4,8}:C[0-9]{2,6}")
        matches(c["question_id"], r"rev-[0-9]{4,8}")
        require(c["id"].split(":")[0] == c["question_id"] and c["question_id"] in known,
                "invalid case reference")
        require(c["id"] not in observed, "duplicate case")
        string(c["response"], 16384, empty=True)
        require(type(c["adversarial"]) is bool, "invalid adversarial flag")
        require(c["response"].strip() or not c["adversarial"], "blank adversarial case")
        observed[c["id"]] = c
        used.add(c["question_id"])
    require(used == set(known), "rubric without cases")
    labels = {}
    for e in er:
        fields(e, {"id", "result", "rationale"})
        matches(e["id"], r"rev-[0-9]{4,8}:C[0-9]{2,6}")
        require(e["id"] in observed and e["id"] not in labels, "unknown or duplicate expectation")
        require(type(e["result"]) is str and e["result"] in RESULTS, "invalid result")
        string(e["rationale"], 8192)
        require((not observed[e["id"]]["response"].strip()) == (e["result"] == "sem-resposta"),
                "absence mismatch")
        labels[e["id"]] = e["result"]
    require(set(labels) == set(observed), "missing expectation")
    return {"questions": len(known), "cases": len(observed),
            "adversarial": sum(c["adversarial"] for c in cr),
            "results": {r: sum(v == r for v in labels.values()) for r in sorted(RESULTS)}}


def main():
    folder = ROOT / "docs/editorial/avaliacao"
    docs = [decode(read_bytes(folder / (name + ".json"))) for name in ("rubricas", "casos", "esperados")]
    result = validate(*docs, lambda name: read_bytes(ROOT / "docs/editorial/revisao" / (name + ".json")))
    # Both current distribution manifests enumerate only lesson IDs and bytes.
    # Their full validation is performed by separate existing CI gates.
    for directory in ("catalog", "modules"):
        index = decode(read_bytes(ROOT / directory / "index.json"))
        require(type(index.get("lessons")) is list, "invalid publication index")
        for entry in index["lessons"]:
            matches(entry.get("id"), r"aula[0-9]{2,4}")
        require(not (ROOT / directory / "avaliacao").exists(), "unexpected evaluation directory")
    print("ASSESSMENT_CORPUS_OK " + json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
