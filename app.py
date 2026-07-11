import os
import tempfile

import streamlit as st

from utils import read_pdf, read_ppt
from chatbot import create_database
from gemini import generate_answer


st.set_page_config(
    page_title="StudyMateAI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyMateAI")
st.write("Upload your PDF or PowerPoint and ask questions about its content.")


if "db" not in st.session_state:
    st.session_state.db = None

if "document_loaded" not in st.session_state:
    st.session_state.document_loaded = False


uploaded_file = st.file_uploader(
    "Upload a PDF or PPTX file",
    type=["pdf", "pptx"]
)


if uploaded_file is not None:

    suffix = os.path.splitext(uploaded_file.name)[1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        temp_file.write(uploaded_file.read())
        file_path = temp_file.name

    with st.spinner("Reading document..."):

        if suffix.lower() == ".pdf":
            text = read_pdf(file_path)

        elif suffix.lower() == ".pptx":
            text = read_ppt(file_path)

        else:
            st.error("Unsupported file format.")
            st.stop()

    with st.spinner("Creating vector database..."):
        st.session_state.db = create_database(text)

    st.session_state.document_loaded = True

    st.success("Document processed successfully!")


if st.session_state.document_loaded:

    question = st.text_input("Ask a question about your document")

    if st.button("Get Answer"):

        if question.strip() == "":
            st.warning("Please enter a question.")

        else:

            with st.spinner("Searching..."):

                docs = st.session_state.db.similarity_search(
                    question,
                    k=3
                )

                context = "\n\n".join(
                    [doc.page_content for doc in docs]
                )

                answer = generate_answer(
                    question=question,
                    context=context
                )

            st.subheader("Answer")
            st.write(answer)

            
    if "history" not in st.session_state:
      st.session_state.history = []

st.session_state.history.append(
    {
        "question": question,
        "answer": answer
    }
)

st.subheader("Chat History")

for item in st.session_state.history:
    st.write("Question:", item["question"])
    st.write("Answer:", item["answer"])
    st.write("---")