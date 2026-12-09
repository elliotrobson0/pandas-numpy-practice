import pandas as pd
df = pd.DataFrame({
    "date": ["2024-01-01", "2024-01-01", "2024-01-02"],
    "product": ["A", "B", "A"],
    "sales": [10, 20, 15]
})
print(df.pivot_table(index="date", columns="product", values="sales", aggfunc="sum"))
