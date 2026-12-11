"""
RECORD CHECK  -  my version
===========================

Name  :  Showmik Dash Shimanto (M01134728)
Lane  :  IT
Date  :  2026-12-11

Run it:   python template.py
"""


def status_of(percent):
    """Return OVER LIMIT, WARNING or OK."""
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"


def check(used, total):
    """Return the free space and the percent used."""
    free = total - used
    percent = (used / total) * 100
    return free, percent


def print_report(hostname, used, total, free, percent, status):
    """Print the report for one server."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {hostname}")
    print("=" * 34)
    print(f"  Used        : {used:>10.2f}")
    print(f"  Total       : {total:>10.2f}")
    print(f"  Free        : {free:>10.2f}")
    print(f"  Percent     : {percent:>10.2f} %")
    print(f"  Status      : {status:>10}")
    print("=" * 34)


over_count = 0

while True:
    hostname = input("Hostname (or quit) : ")
    if hostname == "quit":
        break
    used = float(input("GB used  : "))
    total = float(input("GB total : "))

    free, percent = check(used, total)
    status = status_of(percent)
    if status == "OVER LIMIT":
        over_count += 1

    print_report(hostname, used, total, free, percent, status)

print("OVER LIMIT count:", over_count)
