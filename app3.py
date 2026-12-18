
import streamlit as st
import asyncio
from SearchAgent import Search_agent_result
from datetime import datetime


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Search Agent",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101827, #172554);
    color: white;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    color: #60A5FA;
}

.subtitle {
    text-align: center;
    color: #CBD5E1;
    font-size: 17px;
    margin-bottom: 30px;
}

.result-card {
    background: rgba(255,255,255,0.08);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-top: 20px;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    background: #2563EB;
    color: white;
    font-weight: bold;
    border: none;
    height: 45px;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None

if "query" not in st.session_state:
    st.session_state.query = ""

if "result_query" not in st.session_state:
    st.session_state.result_query = ""


# ---------------- CALLBACK FUNCTIONS ----------------

# Clear search input and result
def clear_search():

    st.session_state.query = ""
    st.session_state.result = None
    st.session_state.result_query = ""


# Load previous search
def load_history(query, result):

    st.session_state.query = query
    st.session_state.result = result
    st.session_state.result_query = query


# Clear complete history
def clear_history():

    st.session_state.history = []
    st.session_state.result = None
    st.session_state.result_query = ""
    st.session_state.query = ""


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🔍 SearchAgent")

    st.caption("Your AI-powered search assistant")

    st.divider()

    st.subheader("⚙️ Settings")

    show_history = st.toggle(
        "Show Search History",
        value=True
    )

    st.divider()

    st.subheader("📚 Search History")

    if show_history:

        if st.session_state.history:

            for i, item in enumerate(
                reversed(st.session_state.history)
            ):

                st.button(
                    item["query"][:30],
                    key=f"history_{i}",
                    on_click=load_history,
                    args=(
                        item["query"],
                        item["result"]
                    )
                )

        else:

            st.info("No search history yet.")

    st.button(
        "🗑️ Clear History",
        on_click=clear_history,
        use_container_width=True
    )

    st.divider()

    st.caption("Powered by your Search Agent")


# ---------------- MAIN PAGE ----------------

st.markdown(
    '<div class="main-title">🤖 AI Search Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask anything and explore information using AI'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- SEARCH INPUT ----------------

st.subheader("🔎 What would you like to search?")

prompt = st.text_input(
    "Enter your query",
    key="query",
    placeholder="Example: Explain Generative AI..."
)

col1, col2 = st.columns([3, 1])

with col1:

    search_button = st.button(
        "🚀 Search Now",
        use_container_width=True
    )

with col2:

    st.button(
        "✖ Clear",
        on_click=clear_search,
        use_container_width=True
    )


# ---------------- SEARCH PROCESS ----------------

if search_button:

    if prompt.strip():

        try:

            with st.spinner(
                "🔍 Searching the web and collecting information..."
            ):

                response = asyncio.run(
                    Search_agent_result(prompt.strip())
                )

            # Store result
            st.session_state.result = response

            st.session_state.result_query = prompt.strip()

            # Store history
            st.session_state.history.append({

                "query": prompt.strip(),

                "result": response,

                "time": datetime.now().strftime(
                    "%d-%m-%Y %H:%M"
                )

            })

            st.success("Search completed successfully!")

        except Exception as e:

            st.error(f"Something went wrong: {e}")

    else:

        st.warning("Please enter a search query.")


# ---------------- DISPLAY RESULT ----------------

if st.session_state.result is not None:

    st.divider()

    st.success("✅ Search completed successfully!")

    st.markdown(
        f"""
        <div class="result-card">
            <h3>📌 Search Result</h3>
            <p><b>Query:</b> {st.session_state.result_query}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("📄 AI Generated Response")

    # Display response
    if isinstance(st.session_state.result, str):

        st.markdown(st.session_state.result)

    elif isinstance(st.session_state.result, (dict, list)):

        st.json(st.session_state.result)

    else:

        st.write(st.session_state.result)

    # Download response
    st.download_button(
        label="⬇️ Download Result",
        data=str(st.session_state.result),
        file_name="search_result.txt",
        mime="text/plain"
    )

    # Raw response
    with st.expander("🔍 View Raw Response"):

        st.code(str(st.session_state.result))


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <center>
        <p style="color:#94A3B8;">
            🤖 AI Search Agent | Built using Python and Streamlit
        </p>
    </center>
    """,
    unsafe_allow_html=True
)
