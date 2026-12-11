# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.
#
# FIXED: TypeError - the value column held numbers stored as TEXT ("87"), and
# text cannot be divided. .astype(float) converts the column to numbers first.

import pandas as pd

df = pd.DataFrame({"value": ["87", "120", "45"], "limit": [100, 100, 100]})

df["value"] = df["value"].astype(float)
df["percent"] = (df["value"] / df["limit"]) * 100
print(df)
