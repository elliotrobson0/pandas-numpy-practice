import pandas as pd
df = pd.DataFrame({
    "category": ["A", "B", "A", "B"],
    "value": [10, 20, 30, 40]
})
print(df.groupby("category").sum())
