import json

def build_vocab(sequences):

    actions = set()

    for seq in sequences:

        for action in seq:

            actions.add(action)

    action_to_idx = {
        action: i
        for i, action in enumerate(sorted(actions))
    }

    idx_to_action = {
        i: action
        for action, i in action_to_idx.items()
    }

    return action_to_idx, idx_to_action


def save_vocab(action_to_idx, path):

    with open(path, "w") as f:

        json.dump(action_to_idx, f)


def load_vocab(path):

    with open(path, "r") as f:

        return json.load(f)
