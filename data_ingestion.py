import pandas as pd

df = pd.read_csv("fund_master.csv")

print("Total Funds:", len(df))
print(df)