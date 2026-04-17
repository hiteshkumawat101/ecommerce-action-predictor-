from models.hybrid_model import HybridModel

model = HybridModel()

sequence = [
    "login",
    "search",
    "view_product"
]

print("\n--- Markov ---")

print(
    model.predict(
        sequence,
        mode="markov"
    )
)

print("\n--- Deep ---")

print(
    model.predict(
        sequence,
        mode="deep"
    )
)

print("\n--- Hybrid ---")

result = model.predict(
    sequence,
    mode="hybrid"
)

# Show top 5

top = sorted(
    result.items(),
    key=lambda x: x[1],
    reverse=True
)[:5]

for k, v in top:

    print(
        f"{k}: {round(v,3)}"
    )
