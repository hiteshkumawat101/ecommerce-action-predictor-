import random
import json
from tqdm import tqdm

# Action vocabulary

ACTIONS = [
    "login",
    "browse_home",
    "search",
    "view_product",
    "add_to_cart",
    "remove_from_cart",
    "checkout",
    "payment",
    "logout"
]

def next_action(current):

    """Simulate realistic transitions"""

    transition_map = {

        "login": [
            ("browse_home", 0.7),
            ("search", 0.3)
        ],

        "browse_home": [
            ("search", 0.4),
            ("view_product", 0.4),
            ("logout", 0.2)
        ],

        "search": [
            ("view_product", 0.6),
            ("search", 0.2),
            ("logout", 0.2)
        ],

        "view_product": [
            ("add_to_cart", 0.5),
            ("search", 0.3),
            ("browse_home", 0.2)
        ],

        "add_to_cart": [
            ("checkout", 0.5),
            ("remove_from_cart", 0.2),
            ("view_product", 0.3)
        ],

        "remove_from_cart": [
            ("browse_home", 0.5),
            ("view_product", 0.5)
        ],

        "checkout": [
            ("payment", 0.8),
            ("browse_home", 0.2)
        ],

        "payment": [
            ("logout", 1.0)
        ]
    }

    options = transition_map.get(current)

    actions = [a for a, _ in options]
    probs = [p for _, p in options]

    return random.choices(actions, probs)[0]


def generate_sequence(max_len=20):

    sequence = ["login"]

    while sequence[-1] != "logout":

        if len(sequence) > max_len:
            sequence.append("logout")
            break

        nxt = next_action(sequence[-1])

        sequence.append(nxt)

    return sequence


def generate_dataset(n_sequences=10000):

    dataset = []

    for _ in tqdm(range(n_sequences)):

        seq = generate_sequence()

        dataset.append(seq)

    return dataset


if __name__ == "__main__":

    dataset = generate_dataset(
        n_sequences=10000
    )

    with open(
        "data/sequences.json",
        "w"
    ) as f:

        json.dump(dataset, f, indent=2)

    print("Dataset saved to data/sequences.json")
import random
import json
from tqdm import tqdm

# Action vocabulary

ACTIONS = [
    "login",
    "browse_home",
    "search",
    "view_product",
    "add_to_cart",
    "remove_from_cart",
    "checkout",
    "payment",
    "logout"
]

def next_action(current):

    """Simulate realistic transitions"""

    transition_map = {

        "login": [
            ("browse_home", 0.7),
            ("search", 0.3)
        ],

        "browse_home": [
            ("search", 0.4),
            ("view_product", 0.4),
            ("logout", 0.2)
        ],

        "search": [
            ("view_product", 0.6),
            ("search", 0.2),
            ("logout", 0.2)
        ],

        "view_product": [
            ("add_to_cart", 0.5),
            ("search", 0.3),
            ("browse_home", 0.2)
        ],

        "add_to_cart": [
            ("checkout", 0.5),
            ("remove_from_cart", 0.2),
            ("view_product", 0.3)
        ],

        "remove_from_cart": [
            ("browse_home", 0.5),
            ("view_product", 0.5)
        ],

        "checkout": [
            ("payment", 0.8),
            ("browse_home", 0.2)
        ],

        "payment": [
            ("logout", 1.0)
        ]
    }

    options = transition_map.get(current)

    actions = [a for a, _ in options]
    probs = [p for _, p in options]

    return random.choices(actions, probs)[0]


def generate_sequence(max_len=20):

    sequence = ["login"]

    while sequence[-1] != "logout":

        if len(sequence) > max_len:
            sequence.append("logout")
            break

        nxt = next_action(sequence[-1])

        sequence.append(nxt)

    return sequence


def generate_dataset(n_sequences=10000):

    dataset = []

    for _ in tqdm(range(n_sequences)):

        seq = generate_sequence()

        dataset.append(seq)

    return dataset


if __name__ == "__main__":

    dataset = generate_dataset(
        n_sequences=10000
    )

    with open(
        "data/sequences.json",
        "w"
    ) as f:

        json.dump(dataset, f, indent=2)

    print("Dataset saved to data/sequences.json")
