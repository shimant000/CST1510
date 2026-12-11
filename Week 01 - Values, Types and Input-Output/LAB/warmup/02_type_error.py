# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: TypeError - input() always gives back text, and text + a number is not
# allowed. Converting with float() turns the text into a number first.

value = float(input("Value: "))

print(value + 1)
