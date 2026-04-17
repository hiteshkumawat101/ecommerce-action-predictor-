from utils.deep_predict import predict

sequence = [
    "login",
    "search",
    "view_product"
]

result = predict(sequence)

print("\nDeep Model Predictions:\n")

for k, v in sorted(
    result.items(),
    key=lambda x: x[1],
    reverse=True
)[:5]:

    print(
        f"{k}: {round(v,3)}"
    )
