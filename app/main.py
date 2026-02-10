from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from app.predict import predict_patient
from app.schema import PatientInput

app = FastAPI(title="Personalized Healthcare Recommendation System")

# Templates & Static files
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


# ---------------- HOME PAGE ----------------
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


# ---------------- HTML FORM PREDICTION ----------------
@app.post("/predict")
def predict(
    request: Request,
    Recency: int = Form(...),
    Frequency: int = Form(...),
    Monetary: float = Form(...),
    Time: int = Form(...)
):
    input_data = {
        "Recency": Recency,
        "Frequency": Frequency,
        "Monetary": Monetary,
        "Time": Time
    }

    prediction, probability = predict_patient(input_data)

    result = (
        "High Priority Patient (Recommended)"
        if prediction == 1
        else "Low Priority Patient"
    )

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "result": result,
            "probability": round(probability, 2)
        }
    )


# ---------------- JSON API ENDPOINT ----------------
@app.post("/api/predict")
def api_predict(data: PatientInput):
    prediction, probability = predict_patient(data.dict())

    return {
        "prediction": prediction,
        "risk_probability": round(probability, 2),
        "message": "High Priority Patient"
        if prediction == 1
        else "Low Priority Patient"
    }
