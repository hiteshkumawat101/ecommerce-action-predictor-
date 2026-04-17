import os
import torch
import json

from models.deep_model import ActionLSTM

_PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def load_model():

    with open(
        os.path.join(_PROJECT_DIR, "models", "vocab.json")
    ) as f:

        action_to_idx = json.load(f)

    idx_to_action = {
        int(v): k
        for k, v in action_to_idx.items()
    }

    vocab_size = len(action_to_idx)

    model = ActionLSTM(vocab_size)

    model.load_state_dict(
        torch.load(
            os.path.join(_PROJECT_DIR, "models", "deep_model.pt"),
            weights_only=True
        )
    )

    model.eval()

    return model, action_to_idx, idx_to_action


def predict(sequence):

    model, action_to_idx, idx_to_action = \
        load_model()

    seq_idx = [
        action_to_idx[a]
        for a in sequence[-3:]
    ]

    x = torch.tensor(
        [seq_idx]
    )

    with torch.no_grad():

        logits = model(x)

        probs = torch.softmax(
            logits,
            dim=1
        )

    probs = probs.numpy()[0]

    results = {}

    for i, p in enumerate(probs):

        results[
            idx_to_action[i]
        ] = float(p)

    return results
