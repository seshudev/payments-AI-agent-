from pathlib import Path


DOCUMENT_PATH = Path(
    "app/rag/documents"
)


def load_documents():

    documents=[]

    for file in DOCUMENT_PATH.glob("*.txt"):

        with open(
            file,
            "r",
            encoding="utf-8"
        ) as f:

            documents.append(
                f.read()
            )

    return documents
            