"""Build ACA Marketplace open enrollment by state, 2017-2026, from CMS state-level public use files.

archive/YYYY-oep-state-level.xlsx (2017-2019) and .csv (2020-2026): CMS Marketplace Open
Enrollment Period State-Level Public Use Files, one per plan year. 2015-2016 are left out:
those years' files cover only the HealthCare.gov states.

Writes data/state-enrollment.csv and data/national.csv. Needs openpyxl.
Run: python3 scripts/build.py
"""
import csv
import hashlib
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())


def num(v):
    if v is None:
        return None
    s = str(v).replace(",", "").replace("$", "").strip()
    if s in ("", "+", "NR", "N/A", "*"):
        return None
    return float(s)


def xlsx_year(year):
    wb = openpyxl.load_workbook(ARCHIVE / f"{year}-oep-state-level.xlsx", read_only=True, data_only=True)
    out = {}
    for prefix, cols in (("(2)", {"New Consumers": "new", "Total Reenrollees": "returning", "Total Re-enrollees": "returning"}),
                         ("(5)", {"Average Premium": "avg_premium", "Average Premium after APTC": "avg_premium_after_aptc", "Consumers with APTC": "with_aptc"})):
        ws = next(w for w in wb.worksheets if w.title.startswith(prefix))
        rows = list(ws.iter_rows(values_only=True))
        h = next(i for i, r in enumerate(rows) if r and "State Abbr." in [str(c).strip() if c else "" for c in r])
        head = [str(c).strip() if c else "" for c in rows[h]]
        idx = {name: head.index(src) for src, name in cols.items() if src in head}
        sel = next(i for i, c in enumerate(head) if c.startswith("Total Number of Consumers Who Have Selected"))
        for r in rows[h + 1:]:
            if not r or str(r[1]).strip() not in STATES:
                continue
            st = str(r[1]).strip()
            rec = out.setdefault(st, {"platform": str(r[2]).strip(), "plan_selections": num(r[sel])})
            for name, i in idx.items():
                rec[name] = num(r[i])
    return out


def csv_year(year):
    with open(ARCHIVE / f"{year}-oep-state-level.csv", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for r in rows:
        r = {k.strip(): v for k, v in r.items() if k}
        st = r["State_Abrvtn"].strip()
        if st not in STATES:
            continue
        out[st] = {"platform": r["Pltfrm"].strip(), "plan_selections": num(r["Cnsmr"]), "new": num(r["New_Cnsmr"]),
                   "returning": num(r["Tot_Renrl"]), "with_aptc": num(r["APTC_Cnsmr"]),
                   "avg_premium": num(r["Avg_Prm"]), "avg_premium_after_aptc": num(r["Avg_Prm_Aftr_APTC"])}
    return out


def fmt(v, money=False):
    if v is None:
        return ""
    return f"{v:.2f}" if money else str(int(round(v)))


def main():
    rows, national = [], []
    for year in range(2017, 2027):
        data = xlsx_year(year) if year <= 2019 else csv_year(year)
        assert set(data) == STATES, (year, STATES - set(data))
        tot = {"plan_selections": 0, "new": 0, "returning": 0, "with_aptc": 0}
        for st in sorted(data):
            d = data[st]
            assert d["plan_selections"] and d["plan_selections"] > 0, (year, st)
            platform = "HealthCare.gov" if d["platform"].upper().startswith("HC") else "State-based"
            rows.append([year, st, platform, fmt(d["plan_selections"]), fmt(d.get("new")), fmt(d.get("returning")),
                         fmt(d.get("with_aptc")), fmt(d.get("avg_premium"), True), fmt(d.get("avg_premium_after_aptc"), True)])
            for k in tot:
                tot[k] += d.get(k) or 0
        national.append([year, int(tot["plan_selections"]), int(tot["new"]), int(tot["returning"]), int(tot["with_aptc"]),
                         sum(1 for st in data if data[st]["platform"].upper().startswith("HC"))])
    with open(ROOT / "data" / "state-enrollment.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "state", "platform", "plan_selections", "new_consumers", "returning_consumers", "consumers_with_aptc",
                    "average_premium", "average_premium_after_aptc"])
        w.writerows(rows)
    with open(ROOT / "data" / "national.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "plan_selections", "new_consumers", "returning_consumers", "consumers_with_aptc", "healthcare_gov_states"])
        w.writerows(national)
    for p in sorted(ARCHIVE.iterdir()):
        print(p.name, hashlib.sha256(p.read_bytes()).hexdigest()[:16])
    print(f"{len(rows)} state-years; national: " + ", ".join(f"{n[0]} {n[1]:,}" for n in national))


if __name__ == "__main__":
    main()
