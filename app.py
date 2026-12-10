import streamlit as st

from chatbot import generate_answer
from retrieval import retrieve_information
from chat_history import (
    initialize_database,
    save_message,
    get_messages,
    clear_history
)

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Helpdesk AI",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------
# DATABASE INITIALIZATION
# --------------------------------

initialize_database()

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #172554);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #60a5fa;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
    margin-bottom: 25px;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

.stChatMessage {
    background-color: #1e293b;
    border-radius: 12px;
    border: 1px solid #334155;
}

h1, h2, h3 {
    color: #93c5fd;
}

p {
    color: #e2e8f0;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.title("🎓 Student Helpdesk")

    st.write("AI-powered Student Support Assistant")

    st.divider()

    st.subheader("Project Information")

    st.write(
        "This chatbot uses Retrieval-Augmented Generation "
        "to answer student questions from a FAQ dataset."
    )

    st.divider()

    st.subheader("Technologies")

    st.write("🐍 Python")
    st.write("🧠 Sentence Transformers")
    st.write("🔍 FAISS")
    st.write("🤖 Groq AI")
    st.write("🗄️ SQLite")
    st.write("🌐 Streamlit")

    st.divider()

    if st.button("🗑️ Clear Chat History", use_container_width=True):

        clear_history()
        st.rerun()

    st.caption("Developed by Ashraf Jameel")

# --------------------------------
# MAIN HEADING
# --------------------------------

st.markdown(
    '<div class="main-title">🎓 Student Helpdesk AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent assistant for student support and information'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------
# SUGGESTED QUESTIONS
# --------------------------------

st.subheader("💡 Suggested Questions")

col1, col2, col3 = st.columns(3)

suggested_question = None

with col1:
    if st.button("📚 Scholarship Information", use_container_width=True):
        suggested_question = "How can I apply for a scholarship?"

with col2:
    if st.button("📝 Examination Hall Ticket", use_container_width=True):
        suggested_question = "How can I download my hall ticket?"

with col3:
    if st.button("🔐 Reset Portal Password", use_container_width=True):
        suggested_question = "How do I reset my student portal password?"

st.divider()

# --------------------------------
# DISPLAY PREVIOUS CHAT HISTORY
# --------------------------------

messages = get_messages()

for role, message, timestamp in messages:

    with st.chat_message(role):
        st.markdown(message)

# --------------------------------
# CHAT INPUT
# --------------------------------

question = st.chat_input("Ask your student-related question...")

# --------------------------------
# PROCESS QUESTION
# --------------------------------

if suggested_question or question:

    user_question = suggested_question if suggested_question else question

    # Save user message
    save_message("user", user_question)

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        with st.spinner("Searching student FAQ dataset..."):

            try:

                answer = generate_answer(user_question)

                st.markdown(answer)

                # Retrieve sources for display
                sources = retrieve_information(user_question)

                if sources:

                    with st.expander("📖 View Retrieved Sources"):

                        for source in sources:

                            st.write(source["content"])

                            st.caption(
                                f"Similarity: {source['score']:.3f}"
                            )

                save_message("assistant", answer)

            except Exception as error:

                answer = "Something went wrong. Please try again."

                st.error(answer)

                st.caption(str(error))

                save_message("assistant", answer)

    st.rerun()