from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_chroma import Chroma

# Load embedding model
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# Load ChromaDB
vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# Load LLM
llm = OllamaLLM(model="llama3.2:3b")


def ask_question(question):
    # Retrieve relevant documents
    docs = vectorstore.similarity_search(question, k=5)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    prompt = f"""
You are a University AI Assistant.

Answer the question using only the provided context.
If the answer is not available in the context,
say that the information is not available.

Context:
{context}

Question:
{question}

Answer:
"""

    return llm.invoke(prompt)


if __name__ == "__main__":
    while True:
        question = input(
            "\nAsk a university question (or exit): "
        )

        if question.lower() == "exit":
            break

        answer = ask_question(question)
        print("\nAnswer:", answer)