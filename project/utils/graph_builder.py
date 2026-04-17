import os

from pyvis.network import Network
from models.markov_model import MarkovModel

_PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def build_graph():

    model = MarkovModel.load(
        os.path.join(_PROJECT_DIR, "models", "markov_model.pkl")
    )

    transitions = model.probabilities

    # Create network

    net = Network(
        height="750px",
        width="100%",
        directed=True,
        notebook=False
    )

    # Collect all unique actions

    all_actions = set()

    for src in transitions:
        all_actions.add(src)
        for dst in transitions[src]:
            all_actions.add(dst)

    # Add nodes

    for action in all_actions:

        net.add_node(
            action,
            label=action,
            shape="dot",
            size=20
        )

    # Add edges

    for src in transitions:

        for dst, prob in \
                transitions[src].items():

            net.add_edge(
                src,
                dst,
                value=prob * 10,
                title=f"{prob:.2f}"
            )

    # Physics settings (force-directed)

    net.force_atlas_2based(
        gravity=-50,
        central_gravity=0.01,
        spring_length=200,
        spring_strength=0.08
    )

    # Save graph

    import os
    os.makedirs("frontend", exist_ok=True)

    net.write_html(
        "frontend/transition_graph.html",
        open_browser=False,
        notebook=False
    )

    print(
        "Graph saved to frontend/transition_graph.html"
    )


if __name__ == "__main__":

    build_graph()
