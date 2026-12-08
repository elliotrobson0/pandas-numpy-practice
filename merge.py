import pandas as pd
users = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"]})
orders = pd.DataFrame({"user_id": [1, 1, 2], "amount": [10, 20, 30]})
merged = orders.merge(users, left_on="user_id", right_on="id")
print(merged)
