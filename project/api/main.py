import os
import sys
import json

# Ensure project root is on the path
_PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, _PROJECT_DIR)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from models.hybrid_model import HybridModel

app = FastAPI(title="Next-Action Prediction API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model once at startup
model = HybridModel()

# Load vocab
_vocab_path = os.path.join(_PROJECT_DIR, "models", "vocab.json")
with open(_vocab_path) as f:
    _vocab = json.load(f)
_actions = sorted(_vocab.keys())


class PredictRequest(BaseModel):
    sequence: list[str]
    mode: str = "hybrid"


@app.get("/actions")
def get_actions():
    return {"actions": _actions}


@app.post("/predict")
def predict(req: PredictRequest):
    predictions = model.predict(req.sequence, mode=req.mode)
    top_action = max(predictions, key=predictions.get) if predictions else None
    return {
        "predictions": predictions,
        "top_action": top_action,
    }
