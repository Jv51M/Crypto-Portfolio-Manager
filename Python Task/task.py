import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

data = {
    "size": [500, 800, 1200, 1500, 2000],
    "rooms": [1, 2, 3, 3, 4],
    "price": [150000, 200000, 300000, 350000, 500000]
}

df = pd.DataFrame(data)

X = df[["size", "rooms"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Predictions:", predictions)
print("Actual:", list(y_test))

plt.scatter(df["size"], df["price"])
plt.xlabel("Size")
plt.ylabel("Price")
plt.show()
