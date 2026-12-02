import streamlit as st
from pathlib import Path
from hashlib import sha256
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag_pipeline import ask_question, vectorstore

st.set_page_config(page_title="University AI Assistant")

st.title("🎓 University AI Assistant")
st.caption("Ask questions based on university documents")

# PDF upload section
uploaded_files = st.sidebar.file_uploader(
    "Upload PDF Documents",
    type=["pdf"],
    accept_multiple_files=True
)

if st.sidebar.button("Process PDFs"):
    if uploaded_files:
        with st.spinner("Processing PDF documents..."):
            for uploaded_file in uploaded_files:
                content = uploaded_file.getvalue()
                file_hash = sha256(content).hexdigest()

                file_path = Path("data") / (
                    file_hash[:16] + "_" + Path(uploaded_file.name).name
                )

                file_path.write_bytes(content)

                loader = PyMuPDFLoader(str(file_path))
                documents = loader.load()

                splitter = RecursiveCharacterTextSplitter(
                    chunk_size=1000,
                    chunk_overlap=200
                )

                chunks = splitter.split_documents(documents)
                chunks = [
                    chunk for chunk in chunks
                    if chunk.page_content.strip()
                ]

                if not chunks:
                    st.sidebar.warning(
                        f"No readable text: {uploaded_file.name}"
                    )
                    continue

                ids = [
                    f"{file_hash}_{i}"
                    for i in range(len(chunks))
                ]

                vectorstore.add_documents(chunks, ids=ids)

                st.sidebar.success(
                    f"Processed: {uploaded_file.name}"
                )
    else:
        st.sidebar.warning("Please upload a PDF file.")

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input(
    "Ask your university question..."
)

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Generating answer..."):
            answer = ask_question(question)
            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )