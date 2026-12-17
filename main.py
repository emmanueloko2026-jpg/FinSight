import pandas as pd

transactions = pd.read_csv("data/transactions.csv")
print(transactions.head(5))
print(transactions.shape)
print(transactions)