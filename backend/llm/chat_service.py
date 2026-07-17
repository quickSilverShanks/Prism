from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

from shared.config import Settings
settings = Settings()

ROLE_MAP = {
    "system": SystemMessage,
    "user": HumanMessage,
    "assistant": AIMessage,
}


class ChatService:

    def __init__(self, model: str, temperature: float, top_p: float, max_tokens: int):
        self.llm = ChatOllama(model=model, base_url=settings.OLLAMA_BASE_URL, temperature=temperature, top_p=top_p, num_predict=max_tokens)


    def generate(self, system_prompt: str, messages: list[dict]) -> str:

        chat_history = []

        if system_prompt.strip():
            chat_history.append(SystemMessage(content=system_prompt))

        for message in messages:
            role = message["role"]
            content = message["content"]
            chat_history.append(ROLE_MAP[role](content=content))

        response = self.llm.invoke(chat_history)

        # debug prints for log
        # print("=" * 80)
        # print(type(response))
        # print(response)
        # print("=" * 80)
        # print("content:", repr(response.content))
        # print("additional_kwargs:", response.additional_kwargs)
        # print("response_metadata:", response.response_metadata)
        # print("=" * 80)

        return response.content