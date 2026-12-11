# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: NameError - status only existed inside check() (it was local).
# The function now RETURNS status, and the caller stores the returned value.

def check(value, limit):
    status = "OVER LIMIT" if value > limit else "OK"
    return status

status = check(87, 100)

print(status)
