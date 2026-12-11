# BROKEN ON PURPOSE.
# Run it, type 23.7 when asked, read the last line, then fix it.
#
# FIXED: ValueError - int("23.7") fails because "23.7" is not a whole number.
# float() can read a decimal number, so use float() instead.

value = float(input("Value: "))

print(value)
