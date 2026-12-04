import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "Area": np.random.randint(500, 4000, n),
    "bedrooms": np.random.randint(1, 6, n),
    "bathrooms": np.random.randint(1, 5, n),
    "Age": np.random.randint(0, 30, n),
    "Location": np.random.choice(
        ["Ahmedabad", "surat", "vadodara"], n

    )

}

df = pd.DataFrame(data)
print(df.head())


location_price = {
    "Ahmedabad": 15,
    "surat": 32,
    "vadodara": 10
}

df["price"] = (
    df["Area"] * 0.012
    + df["bedrooms"] * 3
    + df["bathrooms"] * 2
    - df["Age"] * 0.4
    + df["Location"].map(location_price)
    + np.random.normal(0, 5, n)
)
print(df["price"])

df.to_csv("house_data.csv", index=False)
print(df)
