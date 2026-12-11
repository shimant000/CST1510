# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: KeyError 'Value' - column names are case-sensitive. The column is
# called "value" (lower case).

import pandas as pd

df = pd.DataFrame({"label": ["R-001", "R-002"], "value": [87, 120], "limit": [100, 100]})

print(df["value"])
