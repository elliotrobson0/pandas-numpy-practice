import pandas as pd
df = pd.DataFrame({"name": ["alice", "bob"], "age": [25, 30]})
df["name_upper"] = df["name"].str.upper()
df["age_group"] = df["age"].apply(lambda a: "young" if a < 28 else "adult")
print(df)
