import streamlit as st
import tempfile
import os

from src.rag_pipeline import create_vector_database, ask_question


# PAGE CONFIG

st.set_page_config(
    page_title="DocuMind | AI PDF Assistant",
    page_icon="📚",
    layout="wide"
)


# CUSTOM CSS

st.markdown("""
<style>

.title {
    font-size: 42px;
    font-weight: 700;
    color: #1e293b;
}

.subtitle {
    font-size: 17px;
    color: #64748b;
}

.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

</style>
""", unsafe_allow_html=True)


# HEADER

st.markdown(
    '<p class="title">📚 DocuMind</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your AI-powered PDF Question Answering Assistant</p>',
    unsafe_allow_html=True
)

st.divider()


# SESSION STATE

if "index" not in st.session_state:
    st.session_state.index = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_name" not in st.session_state:
    st.session_state.document_name = None


# SIDEBAR

with st.sidebar:

    st.header("📄 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file:

        st.success(f"Selected: {uploaded_file.name}")

        if st.button("Process Document", use_container_width=True):

            progress_bar = st.progress(0)

            status_text = st.empty()

            def show_progress(progress, message):

                progress_bar.progress(progress)

                status_text.info(message)

            temp_path = None

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())

                    temp_path = temp_file.name

                index, chunks = create_vector_database(
                    temp_path,
                    progress_callback=show_progress
                )

                st.session_state.index = index

                st.session_state.chunks = chunks

                st.session_state.chat_history = []

                st.session_state.document_name = uploaded_file.name

                status_text.success(
                    "✅ Document processed successfully!"
                )

                st.balloons()

            except Exception as e:

                status_text.error(
                    f"Processing failed: {e}"
                )

            finally:

                if temp_path and os.path.exists(temp_path):

                    os.remove(temp_path)


# MAIN CHAT

st.subheader("💬 Ask Questions")

if st.session_state.index is None:

    st.info(
        "Upload and process a PDF document to start asking questions."
    )

else:

    st.success(
        f"📚 Active Document: {st.session_state.document_name}"
    )

    if st.button("🗑️ Clear Chat"):

        st.session_state.chat_history = []

        st.rerun()

    # DISPLAY CHAT HISTORY

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                st.caption(
                    "📌 Source pages: " +
                    ", ".join(map(str, message["sources"]))
                )

    # QUESTION INPUT

    question = st.chat_input(
        "Ask something about your document..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Finding your answer..."):

                try:

                    answer, sources = ask_question(
                        st.session_state.index,
                        st.session_state.chunks,
                        question
                    )

                    st.markdown(answer)

                    if sources:

                        st.caption(
                            "📌 Source pages: " +
                            ", ".join(map(str, sources))
                        )

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:

                    st.error(
                        f"Unable to generate answer: {e}"
                    )