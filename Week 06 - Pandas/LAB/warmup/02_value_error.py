# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: ValueError "All arrays must be of the same length" - label had 3
# values but value had only 2. Every column needs one value per row.

import pandas as pd

df = pd.DataFrame({
    "label": ["R-001", "R-002", "R-003"],
    "value": [87, 120, 45],
})
print(df)
