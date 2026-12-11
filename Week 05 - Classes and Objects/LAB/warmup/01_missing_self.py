# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: TypeError "takes 1 positional argument but 2 were given".
# Python passes the object itself as the first argument of every method, so
# the first parameter must be self. percent then comes after it.

class Record:
    def status(self, percent):
        return percent

r = Record()
print(r.status(95))
