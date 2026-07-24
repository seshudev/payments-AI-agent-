from app.rag.vector_store import create_vector_store


print("Creating vector database...")


vector_db = create_vector_store()


print("Vector database created successfully")


query = "What should happen when payment gateway timeout occurs?"


results = vector_db.similarity_search(
    query,
    k=2
)


print("\nSearch Results:\n")


for result in results:

    print("----------------")

    print(result.page_content)