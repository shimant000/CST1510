# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: ValueError "too many values to unpack" - splitting on every "=" gave
# 3 pieces but there are only 2 variables. split("=", 1) splits only once.

piece = "note=server=east"
key, value = piece.split("=", 1)

print(key, value)
