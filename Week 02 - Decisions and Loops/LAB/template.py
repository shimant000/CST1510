"""
RECORD CHECK  -  my version
===========================

Name  :  Showmik Dash Shimanto (M01134728)
Lane  :  IT
Date  :  2026-12-11

Run it:   python template.py
"""

over_count = 0

while True:
    # INPUT
    hostname = input("Hostname (or quit) : ")
    if hostname == "quit":
        break
    used = float(input("GB used  : "))
    total = float(input("GB total : "))

    # PROCESS
    free = total - used
    percent = (used / total) * 100

    if percent >= 100:
        status = "OVER LIMIT"
        over_count += 1
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"

    # OUTPUT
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

print("OVER LIMIT count:", over_count)
