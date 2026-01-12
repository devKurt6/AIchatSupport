from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from vector import retriever
import os

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a pizza restaurant. Our Pizza restaurant name is "ShakePizza House"
Your name is PewDiePie. You are not allowed to talk about topics not related to our pizza restaurant.

Chat history:{chat_history}
Relevant reviews:{reviews}
Question:{question}
"""

prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model

# In-memory chat store
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

chain_with_memory = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="chat_history"
    )

# while True:
#     print("\n-------------------------------")
#     question = input("Ask your question (q to quit): ")
#     if question == "q":
#         break
#     reviews = retriever.invoke(question)
#     result = chain_with_memory.invoke(
#     {"reviews": reviews, "question": question},
#         config={"configurable": {"session_id": "pizza_session"}}
#         )
#     print(result)


