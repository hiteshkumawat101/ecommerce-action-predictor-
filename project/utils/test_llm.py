from llm.explainer import LLMExplainer

explainer = LLMExplainer()

sequence = [

    "login",

    "search",

    "view_product"

]

predicted_action = "add_to_cart"

result = explainer.explain(

    sequence,

    predicted_action
)

print("\nLLM Explanation:\n")

print(result)
