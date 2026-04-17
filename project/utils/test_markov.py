from models.markov_model import MarkovModel

# Load model

model = MarkovModel.load(
    "models/markov_model.pkl"
)

# Test prediction

action = "view_product"

predictions = model.predict(action)

print("\nPredictions for:", action)

for k, v in predictions.items():

    print(
        f"{k}: {round(v,3)}"
    )
