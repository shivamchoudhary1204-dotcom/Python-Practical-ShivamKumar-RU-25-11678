# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 4
# Question No : 4.2
# Title       : Structured Data ETL Pipeline
# ===============================================================
"""Creates students.csv, computes summary statistics, filters by a threshold
and exports formatted JSON, XML and a styled HTML report."""

import csv
import html
import json
import os
import statistics
import xml.etree.ElementTree as ET
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students.csv")
JSON_FILE = os.path.join(BASE_DIR, "students.json")
XML_FILE = os.path.join(BASE_DIR, "students.xml")
HTML_FILE = os.path.join(BASE_DIR, "students_report.html")
THRESHOLD = 75.0

SAMPLE_RECORDS = [
    (1, "Aarav Mehta", "CSE", 88.5, "Pass"),
    (2, "Diya Sharma", "ECE", 72.0, "Pass"),
    (3, "Rohan Verma", "ME", 35.5, "Fail"),
    (4, "Sneha Patel", "CSE", 91.0, "Pass"),
    (5, "Karan Singh", "CE", 64.5, "Pass"),
    (6, "Ishita Rao", "ECE", 79.0, "Pass"),
    (7, "Vivek Kumar", "ME", 58.0, "Pass"),
    (8, "Meera Nair", "CSE", 83.5, "Pass"),
    (9, "Arjun Das", "CE", 38.0, "Fail"),
    (10, "Pooja Joshi", "ECE", 95.0, "Pass"),
    (11, "Manish Yadav", "ME", 76.5, "Pass"),
    (12, "Tanvi Gupta", "CE", 81.0, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(SAMPLE_RECORDS)
    print(f"Created {CSV_FILE} with {len(SAMPLE_RECORDS)} records.")


def read_csv():
    records = []
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            records.append({"ID": int(row["ID"]), "Name": row["Name"], "Branch": row["Branch"],
                            "Score": float(row["Score"]), "Status": row["Status"]})
    return records


def compute_stats(records):
    scores = [r["Score"] for r in records]
    overall = {"count": len(scores), "mean": round(statistics.mean(scores), 2),
               "min": min(scores), "max": max(scores)}
    groups = {}
    for r in records:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    per_branch = {b: {"count": len(v), "mean": round(statistics.mean(v), 2), "min": min(v), "max": max(v)}
                  for b, v in sorted(groups.items())}
    return overall, per_branch


def export_json(records, overall, per_branch, filtered):
    payload = {"generated_at": datetime.now().isoformat(timespec="seconds"),
               "threshold": THRESHOLD, "overall": overall, "per_branch": per_branch,
               "above_threshold": filtered, "records": records}
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def export_xml(records, overall, per_branch, filtered):
    root = ET.Element("report", generated_at=datetime.now().isoformat(timespec="seconds"))
    summary = ET.SubElement(root, "summary")
    for key, value in overall.items():
        ET.SubElement(summary, key).text = str(value)
    branches = ET.SubElement(root, "branches")
    for name, s in per_branch.items():
        b = ET.SubElement(branches, "branch", name=name)
        for key, value in s.items():
            ET.SubElement(b, key).text = str(value)
    students = ET.SubElement(root, "students", threshold=str(THRESHOLD))
    for r in records:
        st = ET.SubElement(students, "student", id=str(r["ID"]),
                           above_threshold=str(r["Score"] >= THRESHOLD).lower())
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(st, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(records, overall, per_branch, filtered):
    def row(cells, tag="td"):
        return "<tr>" + "".join(f"<{tag}>{html.escape(str(c))}</{tag}>" for c in cells) + "</tr>"

    branch_rows = "\n".join(row([b, s["count"], s["mean"], s["min"], s["max"]]) for b, s in per_branch.items())
    top_rows = "\n".join(row([r["ID"], r["Name"], r["Branch"], r["Score"], r["Status"]]) for r in filtered)
    all_rows = "\n".join(
        f'<tr class="{"hi" if r["Score"] >= THRESHOLD else ""}">'
        + "".join(f"<td>{html.escape(str(r[k]))}</td>" for k in ("ID", "Name", "Branch", "Score", "Status"))
        + "</tr>" for r in records)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Student Performance Report</title>
<style>
  body {{ font-family: Segoe UI, Arial, sans-serif; background: #f4f6fb; color: #222; margin: 0; padding: 30px; }}
  h1 {{ text-align: center; color: #1f3a93; }}
  h2 {{ color: #1f3a93; border-bottom: 2px solid #1f3a93; padding-bottom: 4px; margin-top: 32px; }}
  table {{ border-collapse: collapse; width: 100%; background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,.1); }}
  th {{ background: #1f3a93; color: #fff; padding: 10px; text-align: left; }}
  td {{ padding: 8px 10px; border-bottom: 1px solid #e3e6ef; }}
  tr:nth-child(even) {{ background: #f8f9fd; }}
  tr.hi td {{ background: #e6f7ec; font-weight: 600; }}
  .cards {{ display: flex; gap: 16px; flex-wrap: wrap; }}
  .card {{ flex: 1; min-width: 140px; background: #fff; padding: 16px; border-radius: 8px;
           box-shadow: 0 2px 6px rgba(0,0,0,.1); text-align: center; }}
  .card b {{ display: block; font-size: 1.6em; color: #1f3a93; }}
  footer {{ text-align: center; margin-top: 30px; color: #777; font-size: .85em; }}
</style>
</head>
<body>
<h1>Student Performance Report</h1>
<div class="cards">
  <div class="card"><b>{overall['count']}</b>Students</div>
  <div class="card"><b>{overall['mean']}</b>Mean score</div>
  <div class="card"><b>{overall['min']}</b>Minimum</div>
  <div class="card"><b>{overall['max']}</b>Maximum</div>
</div>
<h2>Branch-wise summary</h2>
<table>{row(["Branch", "Count", "Mean", "Min", "Max"], "th")}
{branch_rows}
</table>
<h2>Students scoring at or above {THRESHOLD}</h2>
<table>{row(["ID", "Name", "Branch", "Score", "Status"], "th")}
{top_rows}
</table>
<h2>All records</h2>
<table>{row(["ID", "Name", "Branch", "Score", "Status"], "th")}
{all_rows}
</table>
<footer>Generated on {datetime.now().strftime('%d-%b-%Y %H:%M:%S')} | Shivam Kumar (RU-25-11678)</footer>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(page)


def main():
    create_csv()
    records = read_csv()
    overall, per_branch = compute_stats(records)
    filtered = [r for r in records if r["Score"] >= THRESHOLD]

    print("\nOverall:", overall)
    print("\nPer branch:")
    for branch, s in per_branch.items():
        print(f"  {branch:<4} count={s['count']}  mean={s['mean']}  min={s['min']}  max={s['max']}")
    print(f"\nStudents with score >= {THRESHOLD}: {len(filtered)}")
    for r in filtered:
        print(f"  {r['ID']:>2} {r['Name']:<14}{r['Branch']:<5}{r['Score']}")

    export_json(records, overall, per_branch, filtered)
    export_xml(records, overall, per_branch, filtered)
    export_html(records, overall, per_branch, filtered)
    print(f"\nExported: {os.path.basename(JSON_FILE)}, {os.path.basename(XML_FILE)}, {os.path.basename(HTML_FILE)}")


if __name__ == "__main__":
    main()
