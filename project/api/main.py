import os
import sys
import json
import math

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


class MultiStepRequest(BaseModel):
    sequence: list[str]
    mode: str = "hybrid"
    steps: int = 5


def compute_confidence(predictions):
    """Compute confidence based on entropy. Low entropy = high confidence."""
    probs = [p for p in predictions.values() if p > 0]
    if not probs:
        return {"level": "none", "score": 0, "message": "No predictions available"}
    entropy = -sum(p * math.log2(p) for p in probs)
    max_entropy = math.log2(len(probs)) if len(probs) > 1 else 1
    normalized = 1 - (entropy / max_entropy) if max_entropy > 0 else 1
    top_prob = max(probs)
    if normalized > 0.5 or top_prob > 0.4:
        level, msg = "high", f"Model is {top_prob*100:.0f}% confident"
    elif normalized > 0.25:
        level, msg = "medium", "Model sees a few likely options"
    else:
        level, msg = "low", "Model is uncertain — predictions are spread out"
    return {"level": level, "score": round(normalized, 3), "message": msg}


@app.get("/actions")
def get_actions():
    return {"actions": _actions}


@app.post("/predict")
def predict(req: PredictRequest):
    predictions = model.predict(req.sequence, mode=req.mode)
    top_action = max(predictions, key=predictions.get) if predictions else None
    confidence = compute_confidence(predictions)
    return {
        "predictions": predictions,
        "top_action": top_action,
        "confidence": confidence,
    }


@app.post("/predict-path")
def predict_path(req: MultiStepRequest):
    """Multi-step prediction: generate a predicted journey."""
    seq = list(req.sequence)
    path = []
    for _ in range(req.steps):
        preds = model.predict(seq, mode=req.mode)
        if not preds:
            break
        top = max(preds, key=preds.get)
        conf = compute_confidence(preds)
        path.append({"action": top, "probability": round(preds[top], 4), "confidence": conf["level"]})
        seq.append(top)
    return {"input_sequence": req.sequence, "predicted_path": path, "full_journey": seq}


@app.post("/compare")
def compare(req: PredictRequest):
    """Compare predictions across all 3 modes."""
    results = {}
    for m in ["markov", "deep", "hybrid"]:
        preds = model.predict(req.sequence, mode=m)
        top = max(preds, key=preds.get) if preds else None
        conf = compute_confidence(preds)
        results[m] = {"predictions": preds, "top_action": top, "confidence": conf}
    return results


@app.post("/whatif")
def whatif(req: PredictRequest):
    """For each possible next action, show what the model would predict after."""
    scenarios = {}
    for action in _actions:
        hypo_seq = list(req.sequence) + [action]
        preds = model.predict(hypo_seq, mode=req.mode)
        top = max(preds, key=preds.get) if preds else None
        scenarios[action] = {"next_top": top, "probability": round(preds.get(top, 0), 4) if top else 0}
    return {"current_sequence": req.sequence, "scenarios": scenarios}
