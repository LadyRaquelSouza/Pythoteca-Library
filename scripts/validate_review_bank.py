"""Validate editorial review batches; does not validate teaching efficacy."""
import json
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    lessons = {x["id"]: x["discipline"] for x in json.loads((ROOT/"modules/index.json").read_text(encoding="utf-8"))["lessons"]}
    stages = {}
    stage = 0
    for line in (ROOT/"docs/editorial/percurso-guiado.md").read_text(encoding="utf-8").splitlines():
        match = re.match(r"^### Etapa (\d+)", line)
        if match:
            stage = int(match[1])
        match = re.match(r"^\| \d+ \| (aula\d+) \|", line)
        if match:
            require(match[1] not in stages and stage > 0, "invalid route")
            stages[match[1]] = stage
    require(set(stages) == set(lessons), "route/catalog mismatch")
    seen, batches, prompts = set(), set(), set()
    eligibility = Counter()
    paths = sorted((ROOT/"docs/editorial/revisao").glob("lote-*.json"))
    require(bool(paths), "no review batches")
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        require(data["editorial_version"] == 1 and data["batch"] == path.stem and data["batch"] not in batches, "invalid batch")
        batches.add(data["batch"])
        require(isinstance(data["exercises"], list) and bool(data["exercises"]), "empty batch")
        for e in data["exercises"]:
            eid = e["id"]
            require(re.fullmatch(r"rev-\d{4,}", eid) and eid not in seen, "invalid or duplicate id: "+eid)
            seen.add(eid)
            for field in ("title","family","prompt","solution","explanation"):
                require(isinstance(e[field], str) and bool(e[field].strip()), eid+" invalid "+field)
            require(re.fullmatch(r"[a-z0-9-]+", e["family"]), eid+" family")
            mods = e["modules"]
            require(isinstance(mods,list) and bool(mods) and len(set(mods)) == len(mods) and all(m in lessons for m in mods), eid+" modules")
            disciplines = e["disciplines"]
            require(isinstance(disciplines,list) and len(set(disciplines)) == len(disciplines) and set(disciplines) == {lessons[m] for m in mods}, eid+" disciplines")
            require(e["primary_discipline"] in disciplines, eid+" primary")
            for field in ("objectives","hints"):
                require(isinstance(e[field],list) and all(isinstance(v,str) and v.strip() for v in e[field]), eid+" "+field)
            require(bool(e["objectives"]), eid+" objectives")
            require(type(e["difficulty"]) is int and 1 <= e["difficulty"] <= 3, eid+" difficulty")
            require(type(e["estimated_minutes"]) is int and e["estimated_minutes"] > 0, eid+" time")
            require(e["origin"] == "autoral" and e["environment"] == "none" and "required" not in e, eid+" editorial contract")
            require(e["format"] in ("text","quiz"), eid+" format")
            if e["format"] == "quiz":
                options = e["options"]
                ids = [o["id"] for o in options]
                require(len(ids) >= 2 and len(set(ids)) == len(ids) and e["answer"] in ids and all(isinstance(o["text"],str) and o["text"].strip() for o in options), eid+" quiz")
            else:
                require("options" not in e and "answer" not in e, eid+" text options")
            prompt = " ".join(e["prompt"].lower().split())
            require(prompt not in prompts, eid+" repeated prompt")
            prompts.add(prompt)
            eligibility[max(stages[m] for m in mods)] += 1
    print(f"Review bank: {len(seen)} exercises, {len(batches)} batches; eligibility by stage: {dict(sorted(eligibility.items()))}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
