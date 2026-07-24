from langchain_community.vectorstores import FAISS

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_core.documents import Document

from app.rag.document_loader import load_documents

from app.rag.embeddings import create_embeddings



def create_vector_store():

    documents = load_documents()


    docs = [
        Document(page_content=text)
        for text in documents
    ]


    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )


    chunks = splitter.split_documents(
        docs
    )


    embeddings = create_embeddings()


    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )


    return vector_store