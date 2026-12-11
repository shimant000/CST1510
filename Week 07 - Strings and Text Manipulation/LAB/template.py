"""
RECORD CHECK  -  my version
===========================

Name  :  Showmik Dash Shimanto (M01134728)
Lane  :  IT
Date  :  2026-12-11

Run it from inside this LAB folder:   python template.py
"""


def parse_line(raw_line):
    """Clean one messy line and return it as a dict."""
    line = raw_line.strip().lower()
    hostname, rest = line.split(",", 1)
    record = {"hostname": hostname.strip()}
    for piece in rest.split(","):
        key, value = piece.split("=")
        record[key.strip()] = float(value.strip())
    return record


def status_of(used, total):
    """Return OVER LIMIT, WARNING or OK."""
    percent = used / total * 100
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"


count = 0
flagged = 0

with open("servers_raw.txt") as f:
    for raw_line in f:
        record = parse_line(raw_line)
        status = status_of(record["used"], record["total"])
        print(record, status)
        count += 1
        if status != "OK":
            flagged += 1

print(f"{count} records, {flagged} flagged")
