from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import numpy as np
import os
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Train on startup if model doesn't exist
if not os.path.exists("model.joblib"):
    data = load_iris()
    X, y = data.data, data.target
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, "model.joblib")
else:
    model = joblib.load("model.joblib")

app = FastAPI(title="Iris Classifier API")
CLASS_NAMES = ["setosa", "versicolor", "virginica"]

class IrisInput(BaseModel):
    sepal_length: float = Field(..., example=5.1)
    sepal_width: float = Field(..., example=3.5)
    petal_length: float = Field(..., example=1.4)
    petal_width: float = Field(..., example=0.2)

class PredictionOutput(BaseModel):
    predicted_class: int
    class_name: str

@app.get("/")
def home():
    return {"message": "API is live"}

@app.post("/predict", response_model=PredictionOutput)
def predict(data: IrisInput):
    features = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
    pred = int(model.predict(features)[0])
    return PredictionOutput(predicted_class=pred, class_name=CLASS_NAMES[pred])
