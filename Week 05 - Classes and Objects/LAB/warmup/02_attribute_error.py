# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: AttributeError "'Record' object has no attribute 'value'".
# __init__ stored the value under the name amount. It is now stored as
# self.value, so the name matches what the rest of the code asks for.

class Record:
    def __init__(self, label, value, limit):
        self.label = label
        self.value = value
        self.limit = limit

r = Record("R-001", 87.0, 100.0)
print(r.value)
