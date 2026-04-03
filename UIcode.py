# UIcode.py
import streamlit as st
from code import get_answer, reset_conversation

# Page config
st.set_page_config(page_title="UET Mardan Rules Q&A", page_icon="🏛️")

st.title("UET Mardan.Rules & Regulations Q&A")
st.markdown("Ask any question about university rules, admissions, exams, fees, or policies.")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of {"role": "user"/"assistant", "content": str, "sources": list}
if "message_count" not in st.session_state:
    st.session_state.message_count = 0
if "chat_active" not in st.session_state:
    st.session_state.chat_active = True

# Max messages (both user and assistant combined)
MAX_MESSAGES = 40

# Sidebar: New Chat button
with st.sidebar:
    if st.button("➕ New Chat", use_container_width=True):
        reset_conversation()
        st.session_state.messages = []
        st.session_state.message_count = 0
        st.rerun()
    # st.markdown(f"**Messages in this chat:** {st.session_state.message_count} / {MAX_MESSAGES}")
    if st.session_state.message_count >= MAX_MESSAGES:
        st.warning("Chat limit reached. Start a new chat.")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "sources" in msg and msg["sources"]:
            with st.expander("📄 Retrieved sources"):
                for i, src in enumerate(msg["sources"], 1):
                    st.write(f"{i}. {src}")

# Input handling (only if under limit)
if st.session_state.message_count < MAX_MESSAGES:
    user_query = st.chat_input("Type your question here...")
    if user_query:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_query})
        st.session_state.message_count += 1
        with st.chat_message("user"):
            st.markdown(user_query)

        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Searching university rules..."):
                response = get_answer(user_query)
            st.markdown(response["answer"])
            if response["sources"]:
                with st.expander("📄 Retrieved sources"):
                    for i, src in enumerate(response["sources"], 1):
                        st.write(f"{i}. {src}")

        # Add assistant message
        st.session_state.messages.append({
            "role": "assistant",
            "content": response["answer"],
            "sources": response["sources"]
        })
        st.session_state.message_count += 1
        st.rerun()
else:
    st.info("Chat limit reached. Please start a new chat using the sidebar button.")