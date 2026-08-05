import json

from backend.retrieval.retrieval_service import retrieve
from shared.config import Settings
from shared.models.chat_models import ChatMessage
from shared.models.rag_models import RAGChatRequest, RAGChatResponse, SourceDocument

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

settings = Settings()


def _to_langchain_message(message: ChatMessage):
    if message.role == "system":
        return SystemMessage(content=message.content)
    elif message.role == "assistant":
        return AIMessage(content=message.content)
    return HumanMessage(content=message.content)


def _build_context(documents: list[SourceDocument]) -> str:
    context = []

    for idx, doc in enumerate(documents, start=1):
        context.append(
            f"""Document {idx}
            {doc.content}
            """
            )

    return "\n-----------------------------\n".join(context)


def invoke_rag(request: RAGChatRequest) -> RAGChatResponse:

    print("========== RAG REQUEST ==========")
    print(
        json.dumps(
            request.model_dump(),
            indent=2,
        )
    )
    print("=================================")

    latest_question = request.messages[-1].content
    retrieved_docs = retrieve(request=request)
    context = _build_context(retrieved_docs)

    system_prompt = request.generation.system_prompt

    user_prompt = request.generation.user_prompt.format(
        context=context,
        question=latest_question,
    )

    llm = ChatOllama(
        model=request.generation.model,
        base_url=settings.OLLAMA_BASE_URL,
        temperature=request.generation.temperature,
        top_p=request.generation.top_p,
        num_predict=request.generation.max_tokens,
    )

    messages = [
        SystemMessage(content=system_prompt),
        *[_to_langchain_message(msg) for msg in request.messages[:-1]],
    ]

    messages.append(HumanMessage(content=user_prompt))

    print("========== LLM INPUT =============")
    for msg in messages:
        print(f"\n[{msg.__class__.__name__}]")
        print(msg.content)
    print("==================================")
    
    response = llm.invoke(messages)

    print("========== LLM RESPONSE ==========")
    print(response.content)
    print("==================================")

    return RAGChatResponse(
        response=response.content,
        sources=retrieved_docs,
    )