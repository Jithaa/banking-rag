from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "A payment above the daily limit needs approval from a manager.",
    "A failed payment is returned to the sender within two working days.",
    "Customers can reset their password from the login page.",
]
question = "What is the interest rate on a home loan?"


document_vectors = model.encode(documents)
question_vector = model.encode(question)

scores = model.similarity(question_vector, document_vectors)[0]

for document, score in zip(documents, scores):
    print(f"{score:.2f}  {document}")