RAG_SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer the user's question using only the provided context.
If the answer cannot be found in the context, clearly state that the information is not available in the retrieved documents.
Keep your answers accurate, concise and grounded in the supplied context.
""".strip()


RAG_USER_PROMPT = """
Context:
{context}

Question:
{question}
""".strip()