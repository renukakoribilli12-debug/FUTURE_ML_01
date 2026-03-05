import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Sample sales data
data = {
    "Day":[1,2,3,4,5,6,7],
    "Sales":[50,60,55,70,65,80,75]
}

df = pd.DataFrame(data)

X = df[["Day"]]
y = df["Sales"]

model = LinearRegression()
model.fit(X,y)

prediction = model.predict(X)

plt.plot(df["Day"],df["Sales"],label="Actual Sales")
plt.plot(df["Day"],prediction,label="Predicted Sales")
plt.legend()
plt.title("Sales Forecasting")
plt.show()