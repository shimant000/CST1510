# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: ValueError "could not convert string to float: 'unknown'" - the data
# itself was bad. Replaced "unknown" with a real number.

raw_line = "srv-01,used=87,total=100"
hostname_part, rest = raw_line.split(",", 1)

for piece in rest.split(","):
    key, value = piece.split("=")
    print(key, float(value))
