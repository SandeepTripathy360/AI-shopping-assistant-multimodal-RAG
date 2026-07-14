import pandas as pd

products = pd.read_csv("data/products.csv")

nike = products[
    products["brand_name"].str.contains("Nike", case=False, na=False)
]

print(nike[["brand_name", "title"]])