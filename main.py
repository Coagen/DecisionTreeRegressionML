from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import pandas as pd
import joblib


app = FastAPI()


# ==========================================
# LOAD MODEL
# ==========================================

model = joblib.load(
    "model\\decision_tree_satisfaction.pkl"
)


# ==========================================
# SERVE FRONTEND
# ==========================================

app.mount(
    "/frontend",
    StaticFiles(directory="frontend"),
    name="frontend"
)


# ==========================================
# REQUEST DATA
# ==========================================

class EmployeeRequest(BaseModel):

    last_evaluation: float

    number_project: int

    average_montly_hours: float

    time_spend_company: int

    Work_accident: int

    promotion_last_5years: int

    dept: str

    salary: str


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():

    return FileResponse(
        "frontend/index.html"
    )


# ==========================================
# PREDICTION
# ==========================================

@app.post("/predict")
def predict(data: EmployeeRequest):

    # Create DataFrame
    input_data = pd.DataFrame([{

        "last_evaluation": data.last_evaluation,

        "number_project": data.number_project,

        "average_montly_hours": data.average_montly_hours,

        "time_spend_company": data.time_spend_company,

        "Work_accident": data.Work_accident,

        "promotion_last_5years":
            data.promotion_last_5years,

        "dept": data.dept,

        "salary": data.salary

    }])


    print("\nInput Data:")
    print(input_data)


    # Make prediction
    prediction = model.predict(input_data)


    print("Prediction:", prediction)


    return {
        "prediction": round(
            float(prediction[0]),
            2
        )
    }

