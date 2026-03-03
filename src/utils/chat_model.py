import os
from huggingface_hub import InferenceClient
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace


def get_chat_model():
    client = InferenceClient(
        api_key=os.environ["HUGGINGFACEHUB_API_TOKEN"]
    )
    
    llm = HuggingFaceEndpoint(
        repo_id="katanemo/Arch-Router-1.5B",
        client=client
    )
    chat_model = ChatHuggingFace(llm=llm)
    return chat_model


__all__ = ["get_chat_model"]