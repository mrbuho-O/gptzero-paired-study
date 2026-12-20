"""Reproduce the tables using only the supplied files and Python 3.10+."""
from collections import Counter
from datetime import datetime
from pathlib import Path
from statistics import median, NormalDist
import csv
import hashlib
import json
import math
import re

root = Path(__file__).resolve().parent
with (root / "observations.csv").open(encoding="utf-8", newline="") as src:
    rows = list(csv.DictReader(src))
texts = json.loads((root / "texts.json").read_text(encoding="utf-8"))
classes = ("ai", "mixed", "human")
scores = {}
for r in rows:
    assert r["detector"] == "2026-11-04-base"
    ps = {c: float(r[c]) for c in classes}
    assert all(0 <= p <= 1 for p in ps.values())
    assert abs(sum(ps.values()) - 1) < 1e-5
    assert max(ps, key=ps.get) == r["label"]
    assert scores.setdefault(r["sha256"], ps) == ps
    if not r["source"]:
        text = texts[r["item"]][r["version"]]
        assert hashlib.sha256(text.encode()).hexdigest() == r["sha256"]
        assert len(text.split()) == int(r["words"])
        assert len(re.split(r"\n\s*\n", text)) == int(r["paragraphs"])
    r.update(ps)


def wilson(hits, n):
    z = NormalDist().inv_cdf(.975)
    frac = hits / n
    mid = frac + z ** 2 / (2 * n)
    spread = z * math.sqrt((frac * (1 - frac) + z ** 2 / (4 * n)) / n)
    return tuple(round(100 * k / (1 + z ** 2 / n), 2)
                 for k in (mid - spread, mid + spread))


def compare(name, stage, n):
    def arm(v):
        chosen = [r for r in rows if r["series"] == name and r["version"] == v]
        out = {r["item"]: r for r in chosen}
        assert len(out) == len(chosen) == n
        counts = Counter(r["label"] for r in chosen)
        print(name, v, [counts[c] for c in classes], "human 95% Wilson",
              wilson(counts["human"], n), "median AI %", median(r["ai"] for r in chosen) * 100)
        return out

    before, after = arm("draft"), arm(stage)
    assert before.keys() == after.keys()
    pairs = [(before[i], after[i]) for i in sorted(before)]
    moves = Counter((a["label"], b["label"]) for a, b in pairs)
    deltas = [100 * (b["ai"] - a["ai"]) for a, b in pairs]
    print("transitions", dict(moves), "median change (pp)", median(deltas))
    print("fell, unchanged, rose", sum(x < 0 for x in deltas), deltas.count(0),
          sum(x > 0 for x in deltas))
    print("identical inputs", sum(a["sha256"] == b["sha256"] for a, b in pairs))
    for label in ("human", "ai"):
        gain = sum(k for (a, b), k in moves.items() if b == label and a != b)
        loss = sum(k for (a, b), k in moves.items() if a == label and a != b)
        total = gain + loss
        tail = sum(math.comb(total, j) for j in range(min(gain, loss) + 1))
        p = min(1., 2 * tail / 2 ** total)
        print(label, "gain", gain, "loss", loss, "two-sided exact McNemar p", p)
    if stage == "voice":
        print("human results", [b["item"] for a, b in pairs if b["label"] == "human"])
        print("mean words", *(sum(int(pair[k]["words"]) for pair in pairs)/n for k in [0, 1]))
        for genre in sorted({b["genre"] for a, b in pairs}):
            print(genre, dict(Counter(b["label"] for a, b in pairs if b["genre"] == genre)))


print(len(rows), "observations,", len(scores), "distinct inputs. Counts in AI, mixed, human order.")
compare("pilot", "edited", 6)
compare("test", "proofread", 18)
compare("test", "voice", 18)
compare("replication", "voice", 10)
assert len(rows) == 224 and len(scores) == 210 and len(texts) == 50
rep = {(r["item"], r["version"]): r for r in rows if r["series"] == "replication"}
for first in ("ai", "human"):
    kept = [(a, rep[i, "voice"]) for (i, v), a in rep.items()
            if v == "draft" and a["label"] == first and rep[i, "voice"]["label"] == "human"]
    print(first, "to human", [(a["item"], round(100 * b["human"], 2),
          int(b["paragraphs"]) - int(a["paragraphs"])) for a, b in kept])
for sample in ({"test", "replication"}, {"prior_books", "prior_other", "recent_books", "park_notices"}):
    unique = {r["sha256"]: r for r in rows if r["series"] in sample}
    print("mixed score exactly zero", sum(r["mixed"] == 0 for r in unique.values()), "of", len(unique))
for series, n in [("prior_books", 19), ("prior_other", 75), ("recent_books", 7), ("park_notices", 5)]:
    group = [r for r in rows if r["series"] == series]
    assert len(group) == n and all(r["source"].startswith("https://") for r in group)
    hits = [r["item"] for r in group if r["label"] == "ai" and r["ai"] >= .75]
    print(series, n, dict(Counter(r["label"] for r in group)), "max AI %",
          max(r["ai"] for r in group) * 100, "cutoff hits", hits)


# The unit here is the event. Report first in every pair, story second.
lock = json.loads((root / "lock.json").read_bytes())
for name, digest in lock["plan"]["hashes"].items():
    assert hashlib.sha256((root / Path(name).name).read_bytes()).hexdigest() == digest
assert lock["model"] == "2026-11-04-base"
assert datetime.fromisoformat(lock["plan"]["utc"]) < datetime.fromisoformat(lock["utc"])
order = {line[:2]: line[3] for line in (root / "assignment.md").read_text(encoding="utf-8").splitlines()
         if re.match(r"^\d\d [RS]\.", line)}
matched = [r for r in rows if r["series"] == "matched"]
by_id = {}
for r in sorted(matched, key=lambda x: x["scored_utc"]):
    key = r["item"][1:] + r["version"][0].upper()
    assert lock["sha256"][key] == r["sha256"]
    assert datetime.fromisoformat(r["scored_utc"]) > datetime.fromisoformat(lock["utc"])
    assert 320 <= int(r["words"]) <= 420
    by_id[key] = r
assert list(by_id) == lock["order"] and len(by_id) == len(matched) == 32
pairs = [(by_id[f"{i:02}R"], by_id[f"{i:02}S"]) for i in range(1, 17)]
def human(r):
    return int(r["label"] == "human")

def summarize(title, subset):
    n = len(subset)
    print(title, n, "events")
    if n == 0:
        return
    for group in zip(*subset):
        hits = sum(map(human, group))
        words = [int(x["words"]) for x in group]
        print(group[0]["version"], dict(Counter(x["label"] for x in group)),
              "human Wilson %", wilson(hits, n), "mean words", sum(words)/n, "range", min(words), max(words))
    diffs = [human(s) - human(r) for r, s in subset]
    print("human gap (pp)", 100 * sum(diffs)/n, "story only", diffs.count(1), "report only", diffs.count(-1))

summarize("Matched", pairs)
print("Report, story", dict(Counter((a["label"], b["label"]) for a, b in pairs)))
g = sum(human(s) > human(r) for r, s in pairs)
l = sum(human(s) < human(r) for r, s in pairs)
tail = sum(math.comb(g+l, j) for j in range(min(g, l)+1))
print("Primary two-sided exact McNemar p", min(1., 2 * tail / 2**(g+l)))
diff = [100 * (b["human"] - a["human"]) for a, b in pairs]
print("Human score differences (pp), median", median(diff), "higher, lower, tied",
      sum(d > 0 for d in diff), sum(d < 0 for d in diff), diff.count(0))
for first in "RS":
    summarize(first+" first", [(r, s) for r, s in pairs if order[r["item"][1:]] == first])
summarize("Within 10%", [(r, s) for r, s in pairs
                         if 10 * abs(int(s["words"]) - int(r["words"])) <= int(r["words"])])
for r, s in pairs:
    print(r["item"], r["topic"], *(f"{x['label']} {100*x['human']:.2f}%" for x in (r,s)))

# Exploratory comparison of review rules on distinct AI documents.
for group in [("pilot",), ("test",), ("replication",), ("matched",),
              ("pilot","test","replication","matched")]:
    sample = {r["sha256"]:r for r in rows if r["series"] in group}
    assert all(not r["source"] for r in sample.values())
    counts = Counter((r["label"], r["ai"] >= .5) for r in sample.values())
    print(group, len(sample), "label and AI score >= 50%", dict(counts))
    print("Any AI signal", sum(r["label"] != "human" for r in sample.values()),
          "AI score >= 50%", sum(r["ai"] >= .5 for r in sample.values()),
          "AI label", sum(r["label"] == "ai" for r in sample.values()))

print("Mixed with AI below 1%", sum(r["label"] == "mixed" and r["ai"] < .01 for r in sample.values()))
writing_order = [(s,r) if order[r["item"][1:]] == "S" else (r,s) for r,s in pairs]
for position in (0,1):
    print("Writing position", position+1, dict(Counter(pair[position]["label"] for pair in writing_order)))
