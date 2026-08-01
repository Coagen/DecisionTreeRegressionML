# 👨‍💼 Employee Satisfaction Prediction using Decision Tree Regression

This project predicts employee satisfaction based on workplace-related attributes using a Decision Tree Regression model.

# Deployment Link

https://decisiontreeregressionml-jqswklxdvwttqv4zahx2x3.streamlit.app/

## Features

- Predict employee satisfaction level
- Automatic preprocessing using Scikit-learn Pipeline
- One-Hot Encoding for categorical features
- Interactive Streamlit application
- FastAPI backend included

## Technologies

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib
- FastAPI

## Input Features

- Last Evaluation
- Number of Projects
- Average Monthly Hours
- Years at Company
- Work Accident
- Promotion in Last 5 Years
- Department
- Salary Level

## Model

Algorithm:

- Decision Tree Regression

## Pipeline

The trained pipeline automatically performs:

- One-Hot Encoding
- Feature Transformation
- Decision Tree Prediction

## Run

```bash
pip install -r requirements.txt
```

```bash
streamlit run app.py
```

## Author

Farhan Ghaffar
