import json
from pathlib import Path

from langchain_core.documents import Document


def load_split_docs(json_file: str | Path) -> list[Document]:
    """
    Load chunk JSON and convert it to a list of LangChain Documents.
    """

    json_file = Path(json_file)

    with open(json_file, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    split_docs = []

    for chunk in chunks:

        metadata = dict(chunk.get("metadata", {}))

        # Include other useful fields from the JSON
        metadata.update({
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "text_length": chunk["text_length"],
            "Header_1": chunk.get("header_1", ""),
            "Header_2": chunk.get("header_2", ""),
            "Header_3": chunk.get("header_3", ""),
            "Header_4": chunk.get("header_4", ""),
            "Header_5": chunk.get("header_5", ""),
        })

        split_docs.append(
            Document(
                page_content=chunk["content"],
                metadata=metadata,
            )
        )

    return split_docs

# example usage: this craetes a list of documents
# split_docs = load_split_docs(
#     "data/processed/Arxiv_Attention_is_all_you_need/chunks/Arxiv_Attention_is_all_you_need.json"
# )

# print(split_docs[0].page_content)
# print(split_docs[0].metadata)
