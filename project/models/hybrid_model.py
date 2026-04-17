import os as _os

from models.markov_model import MarkovModel
from utils.deep_predict import predict as deep_predict

_PROJECT_DIR = _os.path.abspath(_os.path.join(_os.path.dirname(__file__), ".."))


class HybridModel:

    def __init__(self,
                 markov_path=None,
                 alpha=0.5):

        if markov_path is None:
            markov_path = _os.path.join(_PROJECT_DIR, "models", "markov_model.pkl")

        """
        alpha controls weight balance

        final_prob =
            alpha * markov +
            (1-alpha) * deep
        """

        self.markov = MarkovModel.load(
            markov_path
        )

        self.alpha = alpha

    def normalize(self, probs):

        total = sum(probs.values())

        if total == 0:
            return probs

        return {
            k: v / total
            for k, v in probs.items()
        }

    def combine(self,
                markov_probs,
                deep_probs):

        combined = {}

        all_actions = set(
            markov_probs.keys()
        ).union(
            deep_probs.keys()
        )

        for action in all_actions:

            m = markov_probs.get(
                action,
                0
            )

            d = deep_probs.get(
                action,
                0
            )

            combined[action] = (
                self.alpha * m
                +
                (1 - self.alpha) * d
            )

        return self.normalize(
            combined
        )

    def predict(self,
                sequence,
                mode="hybrid"):

        last_action = sequence[-1]

        markov_probs = \
            self.markov.predict(
                last_action
            )

        deep_probs = \
            deep_predict(sequence)

        if mode == "markov":
            return markov_probs

        elif mode == "deep":
            return deep_probs

        elif mode == "hybrid":

            # Dynamic weights: short sequences
            # trust Markov more, longer sequences
            # trust Deep more (has more context)
            if len(sequence) <= 2:
                alpha = 0.7
            else:
                alpha = 0.3

            old_alpha = self.alpha
            self.alpha = alpha
            result = self.combine(
                markov_probs,
                deep_probs
            )
            self.alpha = old_alpha
            return result

        else:
            raise ValueError(
                "Invalid mode"
            )
