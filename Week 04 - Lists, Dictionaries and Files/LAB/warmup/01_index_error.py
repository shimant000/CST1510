# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: IndexError - a list of 3 items has positions 0, 1 and 2. There is no
# position 3. The last item is labels[2] (or labels[-1]).

labels = ["R-001", "R-002", "R-003"]

print(labels[-1])
