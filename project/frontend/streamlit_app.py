import streamlit as st
import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.hybrid_model import HybridModel
from llm.explainer import LLMExplainer


# -------------------------
# Page Setup
# -------------------------

st.set_page_config(
    page_title="Next Action Predictor",
    layout="wide"
)

st.title(
    "Next-Action Prediction Engine"
)


# -------------------------
# Load Models
# -------------------------

@st.cache_resource
def load_model():

    return HybridModel()


@st.cache_resource
def load_explainer():

    return LLMExplainer()


model = load_model()
explainer = load_explainer()


# -------------------------
# Mode Selector
# -------------------------

mode = st.selectbox(

    "Select Prediction Mode",

    [
        "markov",
        "deep",
        "hybrid"
    ]
)


# -------------------------
# Layout Columns
# -------------------------

col1, col2 = st.columns(2)


# -------------------------
# LEFT: Graph Visualization
# -------------------------

with col1:

    st.subheader("Transition Graph")

    graph_path = \
        "frontend/transition_graph.html"

    if os.path.exists(graph_path):

        with open(
            graph_path,
            "r",
            encoding="utf-8"
        ) as f:

            html_data = f.read()

        st.components.v1.html(
            html_data,
            height=750
        )

    else:

        st.warning(
            "Run graph_builder.py first."
        )


# -------------------------
# RIGHT: Predictions
# -------------------------

with col2:

    st.subheader("Next Action Predictions")

    sequence_input = st.text_input(

        "Enter sequence (comma-separated)",

        "login, search, view_product"
    )

    sequence = [

        s.strip()

        for s in sequence_input.split(",")
    ]

    if st.button("Predict Next Action"):

        predictions = model.predict(

            sequence,

            mode=mode
        )

        # Sort results

        top_preds = sorted(

            predictions.items(),

            key=lambda x: x[1],

            reverse=True

        )[:5]

        st.write("Top Predictions:")

        for action, prob in top_preds:

            st.progress(prob)

            st.write(
                f"{action}: {prob:.3f}"
            )

        # LLM Explanation

        next_action = max(
            predictions,
            key=predictions.get
        )

        explanation = explainer.explain(
            sequence,
            next_action
        )

        st.subheader("Explanation")

        st.json(explanation)


# -------------------------
# Sandbox Mode (Bonus)
# -------------------------

st.subheader("Sandbox Sequence Extension")

sandbox_input = st.text_input(

    "Enter starting sequence",

    "login, search"
)

steps = st.slider(

    "Number of future steps",

    1,

    10,

    5
)


if st.button("Extend Sequence"):

    sequence = [

        s.strip()

        for s in sandbox_input.split(",")
    ]

    generated = sequence.copy()

    for _ in range(steps):

        preds = model.predict(

            generated,

            mode=mode
        )

        if len(preds) == 0:

            break

        next_action = max(

            preds,

            key=preds.get
        )

        generated.append(next_action)

    st.write(

        "Generated Path:"
    )

    st.write(" → ".join(generated))
