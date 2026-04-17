from rag.retrieval import SequenceRetriever

retriever = SequenceRetriever.load(

    "rag/retriever.pkl"

)

query = [

    "login",

    "search",

    "view_product"

]

results = retriever.retrieve(

    query,

    top_k=3
)

print("\nRetrieved Sequences:\n")

for seq in results:

    print(" → ".join(seq))
