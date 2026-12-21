"""Build data/survey.json from the analytic-continuation survey's index.

Source: https://github.com/lukassaul/oeis-analytic-continuation, data/sequence-index.csv
Usage:  python3 scripts/build_survey_json.py path/to/sequence-index.csv
Output: {"source": ..., "classes": [...], "s": {"45": [status, class_index], ...}}
Status codes: f = continuation found, x = nonexistence proved, n = none found, p = pending.
"""
import csv, json, sys
CODES = {"found": "f", "nonexistence_proved": "x", "no_continuation_found": "n", "pending": "p"}
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
classes, cidx, out = [], {}, {}
for r in rows:
    code = CODES.get(r["continuation_status"], "p")
    cls = r["mathematical_class"].strip()
    if code == "p" and not cls:
        continue
    if cls and cls not in cidx:
        cidx[cls] = len(classes); classes.append(cls)
    out[str(int(r["oeis_id"][1:]))] = [code, cidx.get(cls, -1)]
json.dump({"source": "lukassaul/oeis-analytic-continuation data/sequence-index.csv",
           "classes": classes, "s": out}, open("data/survey.json", "w"), separators=(",", ":"))
print(len(out), "entries,", len(classes), "classes")
