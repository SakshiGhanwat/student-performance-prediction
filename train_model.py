
# import pandas as pd
# import numpy as np

# np.random.seed(42)

# n = 1000

# study_hours = np.random.uniform(1, 10, n)
# attendance = np.random.uniform(40, 100, n)
# previous_marks = np.random.uniform(30, 95, n)
# sleep_hours = np.random.uniform(4, 10, n)

# # Generate demo target values
# marks = (
#     study_hours * 4
#     + attendance * 0.2
#     + previous_marks * 0.4
#     + sleep_hours * 1.5
#     + np.random.normal(0, 5, n)
# )

# marks = np.clip(marks, 0, 100)

# data = pd.DataFrame({
#     "study_hours": study_hours,
#     "attendance": attendance,
#     "previous_marks": previous_marks,
#     "sleep_hours": sleep_hours,
#     "marks": marks
# })

# data.to_csv("dataset/student_data.csv", index=False)

# print("Dataset created successfully!")
# print(data.head())


import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("dataset/student_data.csv")

# Features
X = data[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "sleep_hours"
    ]
]

# Target
y = data["marks"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Save model
joblib.dump(model, "model/student_model.pkl")

print("Model trained and saved successfully!")
