from langchain_openai import OpenAIEmbeddings
from app.config import OPENAI_API_KEY


def create_embeddings():

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=OPENAI_API_KEY
    )

    return embeddings