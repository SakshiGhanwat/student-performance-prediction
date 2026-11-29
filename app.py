
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import joblib
import numpy as np

app = FastAPI(
    title="Student Performance Prediction API",
    description="Predict student exam marks using Machine Learning",
    version="1.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained ML model
model = joblib.load("model/student_model.pkl")


# Input validation
class StudentData(BaseModel):

    study_hours: float = Field(ge=0, le=24)
    attendance: float = Field(ge=0, le=100)
    previous_marks: float = Field(ge=0, le=100)
    sleep_hours: float = Field(ge=0, le=24)


# Frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("templates/index.html")


# Prediction API
@app.post("/predict")
def predict(data: StudentData):

    features = np.array([[
        data.study_hours,
        data.attendance,
        data.previous_marks,
        data.sleep_hours
    ]])

    prediction = model.predict(features)[0]

    return {
        "success": True,
        "predicted_marks": round(float(prediction), 2),
        "message": "Prediction successful"
    }


@app.get("/health")
def health():
    return {"status": "API is running"}
