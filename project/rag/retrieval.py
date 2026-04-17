import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SequenceRetriever:

    def __init__(self):

        self.vectorizer = TfidfVectorizer()
        self.sequences = []
        self.sequence_texts = []
        self.matrix = None

    def sequence_to_text(self, seq):

        return " ".join(seq)

    def fit(self, sequences):

        """
        Train TF-IDF on sequences
        """

        self.sequences = sequences

        self.sequence_texts = [

            self.sequence_to_text(seq)

            for seq in sequences
        ]

        self.matrix = self.vectorizer.fit_transform(

            self.sequence_texts

        )

    def retrieve(self, query_seq, top_k=3):

        """
        Find similar sequences
        """

        query_text = self.sequence_to_text(

            query_seq

        )

        query_vec = self.vectorizer.transform(

            [query_text]

        )

        sims = cosine_similarity(

            query_vec,

            self.matrix

        )[0]

        top_indices = sims.argsort()[-top_k:][::-1]

        results = [

            self.sequences[i]

            for i in top_indices

        ]

        return results

    def save(self, path):

        with open(path, "wb") as f:

            pickle.dump(self, f)

    @staticmethod
    def load(path):

        with open(path, "rb") as f:

            return pickle.load(f)


# ----------------------------
# Train Retriever
# ----------------------------

if __name__ == "__main__":

    with open(

        "data/sequences.json",

        "r"

    ) as f:

        sequences = json.load(f)

    retriever = SequenceRetriever()

    print("Training RAG retriever...")

    retriever.fit(sequences)

    retriever.save(

        "rag/retriever.pkl"

    )

    print("Retriever saved!")
