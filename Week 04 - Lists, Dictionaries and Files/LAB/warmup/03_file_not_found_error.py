# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: FileNotFoundError - there is no records.txt in this folder. The data
# file for this lab is records_sample.txt, one folder up (in LAB).
# Run this file from inside the warmup folder.

with open("../records_sample.txt") as f:
    print(f.read())
