"""
RECORD CHECK  -  my version
===========================

Name  :  Showmik Dash Shimanto (M01134728)
Lane  :  IT
Date  :  2026-12-11

Run it:   python template.py
"""

# INPUT
hostname = input("Hostname : ")
used = float(input("GB used  : "))
total = float(input("GB total : "))

# PROCESS
free = total - used
percent = (used / total) * 100

# extra line: GB left before the disk is 90% full (90% is when servers usually warn)
to_warning = total * 0.9 - used

# OUTPUT
print()
print("=" * 34)
print(f"  RECORD CHECK  -  {hostname}")
print("=" * 34)
print(f"  Used        : {used:>10.2f}")
print(f"  Total       : {total:>10.2f}")
print(f"  Free        : {free:>+10.2f}")
print(f"  Percent     : {percent:>10.2f} %")
print(f"  To 90%      : {to_warning:>+10.2f}")
print("=" * 34)
