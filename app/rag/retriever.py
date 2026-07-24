from app.rag.vector_store import create_vector_store


vector_store = create_vector_store()


def retrieve_context(query):

    results = vector_store.similarity_search(
        query,
        k=2
    )

    context = "\n\n".join(
        [
            result.page_content
            for result in results
        ]
    )

    return context