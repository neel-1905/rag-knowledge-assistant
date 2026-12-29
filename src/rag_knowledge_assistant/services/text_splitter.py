from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(
    documents: list[dict], chunk_size: int = 1000, chunk_overlap: int = 200
) -> list[dict]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []

    for document in documents:
        split_texts = splitter.split_text(document["text"])

        for index, chunk in enumerate(split_texts):
            chunks.append(
                {
                    "text": chunk,
                    "metadata": {
                        **document["metadata"],
                        "chunk_index": index,
                    },
                }
            )

    return chunks
