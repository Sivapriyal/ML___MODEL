import streamlit as st
from SearchAgent import Search_agent_result
import asyncio


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Smart Assistant",
    page_icon="🤖",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(
        135deg,
        #0f172a,
        #1e1b4b,
        #312e81
    );
    color: white;
}

/* Heading */
.main-title {
    font-size: 45px;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(
        90deg,
        #38bdf8,
        #818cf8,
        #f472b6
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Chat message */
[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Buttons */
.stButton > button {
    border-radius: 15px;
    background: linear-gradient(
        90deg,
        #6366f1,
        #a855f7
    );
    color: white;
    border: none;
    padding: 12px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #ec4899,
        #8b5cf6
    );
    color: white;
    transform: scale(1.03);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_question" not in st.session_state:
    st.session_state.selected_question = None


# SIDEBAR
with st.sidebar:

    st.title("🤖 AI Assistant")

    st.markdown("### Your Personal AI Companion")

    st.divider()

    st.subheader("Settings")

    show_history = st.toggle(
        "Show Chat History",
        value=True
    )

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.selected_question = None
        st.rerun()

    st.divider()

    st.markdown("### About")
    st.info(
        "An intelligent chatbot powered by "
        "your AI Search Agent."
    )


# MAIN HEADER
st.markdown(
    '<div class="main-title">🤖 AI Smart Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask anything. Explore ideas. Discover answers.'
    '</div>',
    unsafe_allow_html=True
)


# WELCOME SCREEN
if len(st.session_state.messages) == 0:

    st.markdown("### 👋 Hello! How can I help you today?")

    st.write("Choose a suggestion or type your own question.")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button(
            "💡 Explain Artificial Intelligence",
            use_container_width=True
        ):
            st.session_state.selected_question = (
                "Explain Artificial Intelligence"
            )

    with col2:
        if st.button(
            "🐍 Learn Python",
            use_container_width=True
        ):
            st.session_state.selected_question = (
                "How can I learn Python?"
            )

    with col3:
        if st.button(
            "🌍 Latest Technology",
            use_container_width=True
        ):
            st.session_state.selected_question = (
                "What are the latest technology trends?"
            )

    st.divider()


# DISPLAY CHAT HISTORY
if show_history:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


# CHAT INPUT
user_input = st.chat_input(
    "✨ Ask me anything..."
)

# HANDLE SUGGESTED QUESTIONS
if st.session_state.selected_question:

    user_input = st.session_state.selected_question

    st.session_state.selected_question = None


# CHATBOT RESPONSE
if user_input:

    # USER MESSAGE
    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # AI RESPONSE
    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            try:

                response = asyncio.run(Search_agent_result(user_input))

                if response is None:
                    response = "Sorry, I couldn't find an answer."

                elif isinstance(response, dict):
                    response = str(
                        response.get("output", response)
                    )

                else:
                    response = str(response)

                st.markdown(response)

            except Exception as e:

                response = f"Something went wrong: {e}"

                st.error(response)

    # SAVE RESPONSE
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })


# FOOTER
st.divider()

st.markdown(
    """
    <p style="
        text-align:center;
        color:#94a3b8;
        font-size:13px;
    ">
        ✨ Powered by AI Search Agent | Built with Streamlit
    </p>
    """,
    unsafe_allow_html=True
)