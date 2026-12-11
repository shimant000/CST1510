# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: TypeError "missing 1 required positional argument: 'warning_at'".
# The function needs two arguments but was called with one. Giving warning_at
# a default value (90) means it can be left out when calling.

def status_of(percent, warning_at=90):
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= warning_at:
        return "WARNING"
    else:
        return "OK"

print(status_of(95))
