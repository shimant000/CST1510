"""
RECORD CHECK  -  my version
===========================

Name  :  Showmik Dash Shimanto (M01134728)
Lane  :  IT
Date  :  2026-12-11

Run it from inside this LAB folder:   python template.py
"""


def load_records(path):
    """Read hostname,used,total lines and return a list of dicts."""
    records = []
    with open(path) as f:
        for line in f:
            label, value, limit = line.strip().split(",")
            records.append({"label": label, "value": float(value), "limit": float(limit)})
    return records


def check_record(value, limit):
    """Return the free space, percent and status for one record."""
    difference = limit - value
    percent = (value / limit) * 100
    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"
    return difference, percent, status


def print_report(label, value, limit, difference, percent, status):
    """Print the report for one record."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {label}")
    print("=" * 34)
    print(f"  Used        : {value:>10.2f}")
    print(f"  Total       : {limit:>10.2f}")
    print(f"  Free        : {difference:>10.2f}")
    print(f"  Percent     : {percent:>10.2f} %")
    print(f"  Status      : {status:>10}")
    print("=" * 34)


# STORE
try:
    records = load_records("servers.txt")
except FileNotFoundError:
    print("servers.txt not found")
    records = []

# PROCESS + OUTPUT
over_count = 0

with open("server_results.txt", "w") as out:
    for r in records:
        difference, percent, status = check_record(r["value"], r["limit"])
        print_report(r["label"], r["value"], r["limit"], difference, percent, status)
        out.write(f"{r['label']},{status}\n")
        if status == "OVER LIMIT":
            over_count += 1

print("OVER LIMIT count:", over_count)
