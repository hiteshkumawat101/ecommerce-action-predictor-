import json
from collections import defaultdict
import pickle


class MarkovModel:

    def __init__(self):

        # transition counts
        self.transitions = defaultdict(
            lambda: defaultdict(int)
        )

        # probability table
        self.probabilities = defaultdict(dict)

    def train(self, sequences):

        """
        Learn transition counts
        """

        for seq in sequences:

            for i in range(len(seq) - 1):

                current = seq[i]
                nxt = seq[i + 1]

                self.transitions[current][nxt] += 1

        self._compute_probabilities()

    def _compute_probabilities(self):

        """
        Convert counts to probabilities
        """

        for current in self.transitions:

            total = sum(
                self.transitions[current].values()
            )

            for nxt in self.transitions[current]:

                prob = (
                    self.transitions[current][nxt]
                    / total
                )

                self.probabilities[current][nxt] = prob

    def predict(self, current_action):

        """
        Predict next action probabilities
        """

        return self.probabilities.get(
            current_action,
            {}
        )

    def save(self, path):

        data = {
            "transitions": {
                k: dict(v)
                for k, v in self.transitions.items()
            },
            "probabilities": dict(self.probabilities)
        }

        with open(path, "wb") as f:

            pickle.dump(data, f)

    @staticmethod
    def load(path):

        with open(path, "rb") as f:

            data = pickle.load(f)

        model = MarkovModel()

        for k, v in data["transitions"].items():
            for k2, v2 in v.items():
                model.transitions[k][k2] = v2

        model.probabilities = defaultdict(
            dict, data["probabilities"]
        )

        return model


# -----------------------------
# Train model (run once)
# -----------------------------

if __name__ == "__main__":

    # Load dataset

    with open(
        "data/sequences.json",
        "r"
    ) as f:

        sequences = json.load(f)

    model = MarkovModel()

    print("Training Markov model...")

    model.train(sequences)

    model.save(
        "models/markov_model.pkl"
    )

    print("Model saved!")
