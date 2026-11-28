
import uuid
import streamlit as st

from document_processor import (
    process_pdf,
    count_session_documents,
    clear_session_documents
)

from agent import run_agent


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="RAG Copilot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG Copilot")

st.subheader(
    "Your Agentic AI Document Research Assistant"
)

st.write(
    "Upload documents, ask questions, "
    "and receive evidence-based answers "
    "with source citations."
)


# =====================================
# SESSION STATE
# =====================================

if "session_id" not in st.session_state:

    st.session_state.session_id = uuid.uuid4().hex

if "indexed" not in st.session_state:

    st.session_state.indexed = False

if "messages" not in st.session_state:

    st.session_state.messages = []


session_id = st.session_state.session_id


# =====================================
# SIDEBAR - DOCUMENT UPLOAD
# =====================================

st.sidebar.header("📂 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# =====================================
# PROCESS DOCUMENTS
# =====================================

if st.sidebar.button(
    "🚀 Process Documents",
    use_container_width=True
):

    if uploaded_files:

        total_chunks = 0
        successful_files = 0
        failed_files = []

        progress = st.sidebar.progress(0)

        with st.spinner(
            "Reading and indexing your documents..."
        ):

            for index, file in enumerate(uploaded_files):

                try:

                    count = process_pdf(
                        file.name,
                        file.getvalue(),
                        session_id=session_id
                    )

                    total_chunks += count
                    successful_files += 1

                    st.sidebar.success(
                        f"Processed: {file.name}"
                    )

                except Exception as e:

                    failed_files.append(
                        f"{file.name}: {str(e)}"
                    )

                progress.progress(
                    (index + 1) / len(uploaded_files)
                )

        # Update indexing status

        document_count = count_session_documents(
            session_id
        )

        st.session_state.indexed = (
            document_count > 0
        )

        if successful_files:

            st.sidebar.success(
                f"Successfully processed "
                f"{successful_files} PDF(s) "
                f"and {total_chunks} chunks!"
            )

        for error in failed_files:

            st.sidebar.error(error)

        if not successful_files:

            st.sidebar.warning(
                "No documents were processed successfully."
            )

    else:

        st.sidebar.warning(
            "Please upload PDF files first."
        )


# =====================================
# DOCUMENT STATUS
# =====================================

st.sidebar.divider()

st.sidebar.subheader("📊 Document Status")

document_count = count_session_documents(
    session_id
)

st.sidebar.metric(
    "Stored document chunks",
    document_count
)

if document_count > 0:

    st.session_state.indexed = True

    st.sidebar.success(
        "Documents ready for questions"
    )

else:

    st.session_state.indexed = False

    st.sidebar.info(
        "Waiting for PDF upload"
    )


# =====================================
# CLEAR DOCUMENTS
# =====================================

if st.sidebar.button(
    "🗑️ Clear Uploaded Documents",
    use_container_width=True
):

    deleted = clear_session_documents(
        session_id
    )

    st.session_state.indexed = False
    st.session_state.messages = []

    st.sidebar.success(
        f"Removed {deleted} document chunks."
    )

    st.rerun()


# =====================================
# DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if "sources" in message:

            with st.expander("📄 View Document Sources"):

                for source in message["sources"]:

                    st.write(
                        f"**{source['source']}** "
                        f"| Page {source['page']}"
                    )

                    st.write(source["text"])

                    st.divider()


# =====================================
# USER QUESTION
# =====================================

question = st.chat_input(
    "Ask something about your documents..."
)


if question:

    # Display user message

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.write(question)

    # Check document availability

    if not st.session_state.indexed:

        st.warning(
            "Please upload and process your PDFs first."
        )

    else:

        # Run AI agents

        with st.chat_message("assistant"):

            with st.spinner(
                "🤖 AI agents are researching your documents..."
            ):

                try:

                    result = run_agent(
                        question,
                        session_id=session_id
                    )

                    answer = result["answer"]

                    # Display answer

                    st.markdown(answer)

                    # Verification status

                    st.caption(
                        "Verification: "
                        + result["verification"]
                    )

                    # =================================
                    # AGENT ACTIVITY
                    # =================================

                    with st.expander(
                        "🤖 Agent Activity"
                    ):

                        st.write(
                            "**1. Planning Agent**"
                        )

                        for query in result["queries"]:

                            st.write("- " + query)

                        st.divider()

                        st.write(
                            "**2. Analysis Agent**"
                        )

                        st.write(
                            "Evidence retrieved:",
                            len(result["evidence"])
                        )

                        st.divider()

                        st.write(
                            "**3. Verification Agent**"
                        )

                        st.write(
                            result["verification"]
                        )

                    # =================================
                    # DOCUMENT SOURCES
                    # =================================

                    with st.expander(
                        "📚 View Retrieved Sources"
                    ):

                        for source in result["evidence"]:

                            st.write(
                                f"📄 **{source['source']}** "
                                f"| Page {source['page']}"
                            )

                            st.write(source["text"])

                            st.divider()

                    # =================================
                    # SAVE CHAT HISTORY
                    # =================================

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": result["evidence"]
                    })

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )


# =====================================
# CLEAR CHAT
# =====================================

if st.sidebar.button(
    "💬 Clear Chat History",
    use_container_width=True
):

    st.session_state.messages = []

    st.rerun()
