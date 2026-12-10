import pandas as pd
df = pd.DataFrame({
    "date": pd.date_range("2024-01-01", periods=10, freq="D"),
    "value": range(10)
})
df = df.set_index("date")
print(df.resample("3D").sum())
