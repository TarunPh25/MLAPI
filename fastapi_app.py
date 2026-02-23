from fastapi import FastAPI
from pydantic import BaseModel, Field
import numpy as np
from sklearn.tree import DecisionTreeClassifier
import uvicorn

# =========================
# Numeric Dataset
# =========================
X = np.array([
    [1, 1],
    [1, 0],
    [0, 1],
    [0, 0],
    [1, 1],
    [0, 0]
])

y = [1, 1, 0, 0, 1, 0]

model = DecisionTreeClassifier()
model.fit(X, y)

# =========================
# Request Schema (NUMBERS)
# =========================
class AthleteInput(BaseModel):
    training: int = Field(..., ge=0, le=1, description="1 = Yes, 0 = No")
    diet: int = Field(..., ge=0, le=1, description="1 = Good, 0 = Poor")

# =========================
# FastAPI App
# =========================
app = FastAPI(title="Athlete Prediction API (Numeric Only)")

@app.post("/predict")
async def predict(data: AthleteInput):
    prediction = model.predict([[data.training, data.diet]])[0]
    return {
        "prediction": int(prediction),
        "meaning": "Athlete" if prediction == 1 else "Not an Athlete"
    }

# =========================
# Run Server
# =========================
if __name__ == "__main__":
    uvicorn.run("fastapi_app:app", host="0.0.0.0", port=8000, reload=True)
