import joblib
import pandas as pd


model = joblib.load(
    "model\\decision_tree_satisfaction.pkl"
)


test_data = pd.DataFrame([{
    "last_evaluation": 0.80,
    "number_project": 5,
    "average_montly_hours": 220,
    "time_spend_company": 4,
    "Work_accident": 0,
    "promotion_last_5years": 0,
    "dept": "sales",
    "salary": "medium"
}])


prediction = model.predict(test_data)

print("Prediction:", prediction)