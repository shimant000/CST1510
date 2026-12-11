# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: TypeError - input() gives text, and text cannot be compared with a
# number using >. float() converts the text to a number first.

limit = 20
value = float(input("Value: "))

if value > limit:
    print("OVER")
else:
    print("OK")
