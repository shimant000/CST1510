# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: AttributeError "'float' object has no attribute 'strip'" - strip()
# is a string method. Strip the text first, then convert it to a float.

value_text = "87"
cleaned = value_text.strip()

value = float(cleaned)
print(value)
