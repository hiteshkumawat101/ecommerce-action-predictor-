import json
import torch
import torch.nn as nn
import torch.optim as optim

from utils.vocab import build_vocab, save_vocab


# ------------------------
# LSTM Model
# ------------------------

class ActionLSTM(nn.Module):

    def __init__(
        self,
        vocab_size,
        embed_dim=32,
        hidden_dim=64
    ):

        super().__init__()

        self.embedding = nn.Embedding(
            vocab_size,
            embed_dim
        )

        self.lstm = nn.LSTM(
            embed_dim,
            hidden_dim,
            batch_first=True
        )

        self.fc = nn.Linear(
            hidden_dim,
            vocab_size
        )

    def forward(self, x):

        x = self.embedding(x)

        out, _ = self.lstm(x)

        out = self.fc(out[:, -1, :])

        return out


# ------------------------
# Prepare Training Data
# ------------------------

def prepare_data(sequences, action_to_idx):

    X = []
    y = []

    window_size = 3

    for seq in sequences:

        idx_seq = [
            action_to_idx[a]
            for a in seq
        ]

        for i in range(len(idx_seq) - window_size):

            X.append(
                idx_seq[i:i+window_size]
            )

            y.append(
                idx_seq[i+window_size]
            )

    return (
        torch.tensor(X),
        torch.tensor(y)
    )


# ------------------------
# Train Model
# ------------------------

def train():

    # Load sequences

    with open(
        "data/sequences.json",
        "r"
    ) as f:

        sequences = json.load(f)

    # Build vocab

    action_to_idx, idx_to_action = \
        build_vocab(sequences)

    save_vocab(
        action_to_idx,
        "models/vocab.json"
    )

    # Prepare dataset

    X, y = prepare_data(
        sequences,
        action_to_idx
    )

    vocab_size = len(action_to_idx)

    model = ActionLSTM(
        vocab_size
    )

    criterion = nn.CrossEntropyLoss()

    optimizer = optim.Adam(
        model.parameters(),
        lr=0.001
    )

    epochs = 10

    for epoch in range(epochs):

        optimizer.zero_grad()

        outputs = model(X)

        loss = criterion(
            outputs,
            y
        )

        loss.backward()

        optimizer.step()

        print(
            f"Epoch {epoch+1}, Loss: {loss.item():.4f}"
        )

    # Save model

    torch.save(
        model.state_dict(),
        "models/deep_model.pt"
    )

    print("Deep model saved!")


if __name__ == "__main__":

    train()
