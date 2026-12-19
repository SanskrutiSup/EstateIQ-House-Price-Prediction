import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
data = pd.read_csv("dataset/house_data.csv")

# Display dataset
print(data)
'''
print("\nFirst 5 rows:")
print(data.head())

print("\nDataset information:")
print(data.info())

print("\nStatistical summary:")
print(data.describe())
'''
# Visualising Area vs Price

plt.figure(figsize=(8, 5))

plt.scatter(data["Area"], data["Price"], color="blue")

plt.title("House Area vs House Price")
plt.xlabel("Area (Square Feet)")
plt.ylabel("Price (Lakhs)")

plt.grid(True)
#plt.show()

# Step 14: Separate Features and Target

X = data[["Area", "Bedrooms", "Bathrooms", "Location"]]

# Convert location names into numerical columns
X = pd.get_dummies(X, columns=["Location"], dtype=int)

y = data["Price"]

print("\nFeatures (X):")
print(X)

print("\nTarget (y):")
print(y)

from sklearn.model_selection import train_test_split

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

print("Training data:", len(X_train))
print("Testing data:", len(X_test))

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

print("Model trained successfully!")

# Predict testing data
y_pred = model.predict(X_test)

from sklearn.metrics import mean_absolute_error, r2_score

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 2))

# Predict house price

# Take house details from the user

area = float(input("Enter house area (sq. ft.): "))
bedrooms = int(input("Enter number of bedrooms: "))
bathrooms = int(input("Enter number of bathrooms: "))
location = input("Enter location (Baner, Wakad, Hinjewadi, Kothrud, Hadapsar): ")

# Create a DataFrame
new_house = pd.DataFrame({
    "Area": [area],
    "Bedrooms": [bedrooms],
    "Bathrooms": [bathrooms],
    "Location": [location]
})

# Convert location into numerical columns
new_house = pd.get_dummies(new_house, columns=["Location"], dtype=int)

# Match columns with training data
new_house = new_house.reindex(columns=X.columns, fill_value=0)

# Predict house price
predicted_price = model.predict(new_house)

print("\nEstimated House Price:", round(predicted_price[0], 2), "Lakhs")

# Evaluate model

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation:")
print("MAE:", mae)
print("MSE:", mse)
print("R2 Score:", r2)

plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred)

plt.xlabel("Actual House Price (Lakhs)")
plt.ylabel("Predicted House Price (Lakhs)")

plt.title("Actual vs Predicted House---Prices")

plt.grid(True)
plt.show()

# Actual vs Predicted Price Graph

plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred, color="blue", label="Predicted Prices")

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    label="Perfect Prediction"
)

plt.xlabel("Actual Price (Lakhs)")
plt.ylabel("Predicted Price (Lakhs)")
plt.title("Actual vs Predicted House Prices")

plt.legend()
plt.grid(True)
plt.show()

comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nActual vs Predicted:")
print(comparison)

import pickle

with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")