import os
import json

from pydantic import ValidationError

from llm.schema import PredictionExplanation

from rag.retrieval import SequenceRetriever

_PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class LLMExplainer:

    def __init__(self):

        # Load retriever

        self.retriever = SequenceRetriever.load(
            os.path.join(_PROJECT_DIR, "rag", "retriever.pkl")
        )

    def format_sequences(self, sequences):

        return [

            " → ".join(seq)

            for seq in sequences
        ]

    def build_prompt(
        self,
        sequence,
        prediction,
        retrieved_sequences
    ):

        sequence_text = \
            " → ".join(sequence)

        retrieved_text = "\n".join(

            self.format_sequences(
                retrieved_sequences
            )

        )

        prompt = f"""
You are an AI assistant explaining next-action predictions.

Current sequence:
{sequence_text}

Predicted next action:
{prediction}

Similar past sequences:
{retrieved_text}

Explain why this prediction is likely.

Return ONLY JSON in this format:

{{
"predicted_action": "...",
"reasoning": "...",
"confidence": 0.0,
"supporting_sequences": ["..."]
}}
"""

        return prompt

    def call_llm(self, prompt):

        from openai import OpenAI

        client = OpenAI(
            api_key=os.environ.get("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1",
        )

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.2
        )

        return response.choices[0].message.content

    def explain(
        self,
        sequence,
        predicted_action
    ):

        retrieved = self.retriever.retrieve(

            sequence,

            top_k=3
        )

        prompt = self.build_prompt(

            sequence,

            predicted_action,

            retrieved
        )

        raw_output = self.call_llm(prompt)

        try:

            parsed = PredictionExplanation.model_validate_json(

                raw_output

            )

            return parsed.model_dump()

        except ValidationError:

            return {

                "error":
                "Invalid LLM response",

                "raw":
                raw_output
            }
