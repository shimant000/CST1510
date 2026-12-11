"""
RECORD CHECK  -  my version
===========================

Name  :  Showmik Dash Shimanto (M01134728)
Lane  :  IT
Date  :  2026-12-11

Run it from inside this LAB folder:   python template.py
"""

import pandas as pd
import matplotlib.pyplot as plt

# LOAD
df = pd.read_csv("servers.csv")

# PROCESS
df["percent"] = (df["used_gb"] / df["total_gb"]) * 100
df["status"] = df["percent"].apply(lambda p: "OVER LIMIT" if p >= 100 else ("WARNING" if p >= 90 else "OK"))

# OUTPUT
print(df)

print()
print(df[df["status"] != "OK"])

print()
print(df.groupby("status")["hostname"].count())

df.to_csv("servers_report.csv", index=False)

df["status"].value_counts().plot(kind="bar")
plt.title("Servers per status")
plt.savefig("servers_status.png")
