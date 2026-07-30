import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.tree import DecisionTreeRegressor

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)


# ==========================================
# LOAD DATA
# ==========================================

data = pd.read_csv("data\\emp.csv")

print("Original dataset shape:", data.shape)


# ==========================================
# REMOVE COMPLETELY EMPTY ROWS
# ==========================================

data = data.dropna(how="all")

print("After removing empty rows:", data.shape)


# ==========================================
# REMOVE EMPLOYEE ID
# ==========================================

data = data.drop(columns=["Emp ID"])


# ==========================================
# FEATURES
# ==========================================

X = data[[
    "last_evaluation",
    "number_project",
    "average_montly_hours",
    "time_spend_company",
    "Work_accident",
    "promotion_last_5years",
    "dept",
    "salary"
]]


# ==========================================
# TARGET
# ==========================================

y = data["satisfaction_level"]


# ==========================================
# CATEGORICAL FEATURES
# ==========================================

categorical_features = [
    "dept",
    "salary"
]


# ==========================================
# PREPROCESSING
# ==========================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


# ==========================================
# MODEL
# ==========================================

model = DecisionTreeRegressor(
    max_depth=8,
    random_state=42
)


# ==========================================
# PIPELINE
# ==========================================

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", model)
])


# ==========================================
# TRAIN / TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


# ==========================================
# TRAIN
# ==========================================

pipeline.fit(X_train, y_train)


# ==========================================
# PREDICT
# ==========================================

y_pred = pipeline.predict(X_test)


# ==========================================
# EVALUATION
# ==========================================

r2 = r2_score(y_test, y_pred)

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = mse ** 0.5


print("\n" + "=" * 40)
print("Decision Tree Regression")
print("=" * 40)

print(f"R² Score : {r2:.4f}")
print(f"MAE      : {mae:.4f}")
print(f"MSE      : {mse:.4f}")
print(f"RMSE     : {rmse:.4f}")

print("=" * 40)

print(
    f"Training Score: "
    f"{pipeline.score(X_train, y_train):.4f}"
)

print(
    f"Testing Score : "
    f"{pipeline.score(X_test, y_test):.4f}"
)

print("=" * 40)


# ==========================================
# SAVE MODEL + PREPROCESSING
# ==========================================

joblib.dump(
    pipeline,
    "model\\decision_tree_satisfaction.pkl"
)

print("Model Saved Successfully!")