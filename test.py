import os

from dotenv import load_dotenv

from chatbot import create_database
from gemini import generate_answer

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found.")

sample_text = """
Artificial Intelligence (AI) is the simulation of human intelligence by machines.
Machine Learning is a subset of AI.
Deep Learning is a subset of Machine Learning.
"""

print("Creating vector database...")

db = create_database(sample_text)

print("Database created successfully.")

question = "What is Machine Learning?"

docs = db.similarity_search(question, k=3)

context = "\n".join(doc.page_content for doc in docs)

answer = generate_answer(
    question=question,
    context=context
)

print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)