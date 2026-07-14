from services.rag import ShoppingRAG
from config import GOOGLE_API_KEY, VECTOR_DB_PATH, COLLECTION_NAME

print("=" * 60)
print("Creating ShoppingRAG...")
print("=" * 60)

rag = ShoppingRAG(
    GOOGLE_API_KEY,
    VECTOR_DB_PATH,
    COLLECTION_NAME
)

print("ShoppingRAG created successfully!")
print()

# -------------------------------------------------------
# Question 1
# -------------------------------------------------------

print("=" * 60)
print("QUESTION 1")
print("=" * 60)

question = "Show Nike polo shirts"

print("User:", question)

answer = rag.ask(question)

print("\nAssistant:\n")
print(answer)

# -------------------------------------------------------
# Question 2
# -------------------------------------------------------

print("\n" + "=" * 60)
print("QUESTION 2")
print("=" * 60)

question = "Only under $30"

print("User:", question)

answer = rag.ask(question)

print("\nAssistant:\n")
print(answer)

# -------------------------------------------------------
# Question 3
# -------------------------------------------------------

print("\n" + "=" * 60)
print("QUESTION 3")
print("=" * 60)

question = "Which one has the best rating?"

print("User:", question)

answer = rag.ask(question)

print("\nAssistant:\n")
print(answer)

# -------------------------------------------------------
# Conversation Memory
# -------------------------------------------------------

print("\n" + "=" * 60)
print("MEMORY")
print("=" * 60)

print(rag.memory.get_history())