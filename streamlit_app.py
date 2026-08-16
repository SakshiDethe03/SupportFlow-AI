import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

from app.graph import graph


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="SupportFlow AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.html(
    """
    <style>

    /* =====================================================
       THEME VARIABLES
       ===================================================== */

    :root {
        --app-bg: #ffffff;
        --sidebar-bg: #f8fafc;
        --card-bg: #f8fafc;
        --input-bg: #ffffff;

        --border: #e5e7eb;
        --text: #111827;
        --muted: #64748b;

        --accent: #2563eb;
        --accent-soft: #eff6ff;

        --success-bg: #ecfdf5;
        --success-text: #047857;

        --hover-bg: #f1f5f9;
        --message-bg: #f8fafc;
    }


    /* =====================================================
       SYSTEM DARK MODE
       ===================================================== */

    @media (prefers-color-scheme: dark) {

        :root {
            --app-bg: #0b0f14;
            --sidebar-bg: #0e131a;
            --card-bg: #151a22;
            --input-bg: #151b24;

            --border: #293241;
            --text: #f3f4f6;
            --muted: #94a3b8;

            --accent: #60a5fa;
            --accent-soft: #172554;

            --success-bg: #063d2c;
            --success-text: #6ee7b7;

            --hover-bg: #171d26;
            --message-bg: #11161e;
        }
    }


    /* =====================================================
       GLOBAL
       ===================================================== */

    .stApp {
        background: var(--app-bg);
        color: var(--text);
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    header[data-testid="stHeader"] button {
        color: var(--muted) !important;
    }


    /* =====================================================
       SIDEBAR
       ===================================================== */

    section[data-testid="stSidebar"] {
        background: var(--sidebar-bg);
        border-right: 1px solid var(--border);
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 2rem;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 5px;
    }

    .brand-icon {
        width: 34px;
        height: 34px;
        border-radius: 10px;

        background: var(--accent-soft);

        display: flex;
        align-items: center;
        justify-content: center;

        font-size: 18px;
    }

    .brand-name {
        font-size: 20px;
        font-weight: 700;
        color: var(--text);
    }

    .brand-subtitle {
        color: var(--muted);
        font-size: 13px;

        margin-left: 44px;
        margin-bottom: 25px;
    }

    .sidebar-section {
        color: var(--muted);

        font-size: 11px;
        font-weight: 700;

        letter-spacing: 1px;
        text-transform: uppercase;

        margin-top: 24px;
        margin-bottom: 10px;
    }

    .sidebar-item {
        padding: 8px 10px;

        color: var(--text);

        font-size: 14px;

        border-radius: 7px;
        margin-bottom: 3px;

        transition: background 0.15s ease;
    }

    .sidebar-item:hover {
        background: var(--hover-bg);
    }

    .online-dot {
        display: inline-block;

        width: 7px;
        height: 7px;

        border-radius: 50%;

        background: #36d399;

        margin-right: 7px;
    }


    /* =====================================================
       MAIN HEADER
       ===================================================== */

    .top-header {
        display: flex;

        align-items: center;
        justify-content: space-between;

        margin-bottom: 35px;
    }

    .top-title {
        font-size: 28px;
        font-weight: 700;

        color: var(--text);

        margin: 0;
    }

    .top-description {
        color: var(--muted);

        font-size: 14px;

        margin-top: 5px;
    }

    .status-pill {
        border: 1px solid var(--border);

        background: var(--success-bg);
        color: var(--success-text);

        padding: 7px 12px;

        border-radius: 20px;

        font-size: 12px;
    }


    /* =====================================================
       WELCOME
       ===================================================== */

    .welcome {
        text-align: center;

        padding: 70px 20px 45px 20px;
    }

    .welcome-icon {
        width: 58px;
        height: 58px;

        margin: auto;

        border-radius: 16px;

        background: var(--accent-soft);
        border: 1px solid var(--border);

        display: flex;
        align-items: center;
        justify-content: center;

        font-size: 28px;

        margin-bottom: 20px;
    }

    .welcome-title {
        font-size: 25px;
        font-weight: 650;

        color: var(--text);

        margin-bottom: 10px;
    }

    .welcome-text {
        max-width: 600px;

        margin: auto;

        color: var(--muted);

        font-size: 14px;
        line-height: 1.7;
    }


    /* =====================================================
       SUGGESTIONS
       ===================================================== */

    .suggestions-title {
        color: var(--muted);

        font-size: 11px;
        font-weight: 700;

        text-transform: uppercase;
        letter-spacing: 1px;

        margin-bottom: 10px;
    }

    .suggestion {
        border: 1px solid var(--border);

        background: var(--card-bg);

        border-radius: 10px;

        padding: 13px 15px;

        color: var(--text);

        font-size: 13px;

        margin-bottom: 8px;

        transition: all 0.15s ease;
    }

    .suggestion:hover {
        background: var(--hover-bg);
        border-color: var(--accent);
    }


    /* =====================================================
       CHAT
       ===================================================== */

    [data-testid="stChatMessage"] {
        border: none;

        background: transparent;

        padding-top: 8px;
        padding-bottom: 8px;
    }

    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
        font-size: 15px;
        line-height: 1.65;
    }

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-assistant"]
    ) {
        background: var(--message-bg);

        border: 1px solid var(--border);

        border-radius: 12px;

        padding: 15px 18px;

        margin: 7px 0;
    }


    /* =====================================================
       CHAT INPUT
       ===================================================== */

    [data-testid="stChatInput"] {
        border-top: none !important;
    }

    [data-testid="stChatInput"] > div {
        background: var(--input-bg);

        border: 1px solid var(--border);

        border-radius: 14px;
    }

    [data-testid="stChatInput"] textarea {
        color: var(--text);
    }


    /* =====================================================
       WORKFLOW
       ===================================================== */

    .workflow-box {
        margin-top: 30px;

        border-top: 1px solid var(--border);

        padding-top: 20px;
    }

    .workflow-title {
        color: var(--muted);

        font-size: 12px;
        font-weight: 700;

        text-transform: uppercase;
        letter-spacing: 1px;

        margin-bottom: 14px;
    }

    .workflow-step {
        display: flex;
        align-items: center;

        gap: 10px;

        padding: 9px 12px;

        background: var(--message-bg);

        border: 1px solid var(--border);

        border-radius: 8px;

        margin-bottom: 6px;

        color: var(--text);

        font-size: 13px;
    }

    .workflow-step:first-child {
        border-color: var(--accent);
    }


    /* =====================================================
       FOOTER
       ===================================================== */

    .footer {
        text-align: center;

        color: var(--muted);

        font-size: 11px;

        padding-top: 35px;
    }

    </style>
    """
)


# =========================================================
# SESSION STATE
# =========================================================

config = {"configurable": {"thread_id": "streamlit"}}

if "messages" not in st.session_state:
    st.session_state.messages = []

if "workflow" not in st.session_state:
    st.session_state.workflow = []


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.html(
        """
    <div class="brand">
        <div class="brand-icon">🤖</div>
        <div class="brand-name">SupportFlow AI</div>
    </div>

    <div class="brand-subtitle">
        Multi-Agent Customer Support
    </div>
    """
    )

    st.html(
        """
    <div class="sidebar-section">System</div>

    <div class="sidebar-item">
        <span class="online-dot"></span>
        System Online
    </div>

    <div class="sidebar-item">
        🧠 LangGraph Orchestration
    </div>

    <div class="sidebar-section">Agents</div>

    <div class="sidebar-item">🧠 Supervisor</div>
    <div class="sidebar-item">🔀 Multi Router</div>
    <div class="sidebar-item">📚 FAQ Agent</div>
    <div class="sidebar-item">📦 Order Agent</div>
    <div class="sidebar-item">👤 Customer Agent</div>
    <div class="sidebar-item">💬 Response Agent</div>
    """
    )

    st.markdown(
        """
        <div class="sidebar-section">Architecture</div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("View Architecture"):
        st.image(
            "assets/architecture-diagram.png",
            use_container_width=True,
        )

    st.markdown(
        """
        <div class="sidebar-section">Try asking</div>

        <div class="suggestion">
            Where is order 5002?
        </div>

        <div class="suggestion">
            What is my current plan?
        </div>

        <div class="suggestion">
            How long does a refund take?
        </div>

        <div class="suggestion">
            What is the order ID of customer 1002?
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    if st.button(
        "🗑 Clear conversation",
        use_container_width=True,
    ):
        st.session_state.messages = []
        st.session_state.workflow = []
        st.rerun()


# =========================================================
# MAIN HEADER
# =========================================================

st.html(
    """
    <div class="top-header">
        <div>
            <div class="top-title">SupportFlow AI</div>
            <div class="top-description">
                Intelligent customer support powered by multi-agent orchestration
            </div>
        </div>

        <div class="status-pill">
            <span class="online-dot"></span>
            Online
        </div>
    </div>
    """
)


# =========================================================
# WELCOME SCREEN
# =========================================================

if not st.session_state.messages:

    st.html(
        """
    <div class="welcome">
        <div class="welcome-icon">🤖</div>

        <div class="welcome-title">
            How can I help you?
        </div>

        <div class="welcome-text">
            Ask about orders, customer accounts, refunds,
            plans, or other support-related questions.
            SupportFlow AI will route your request to the
            appropriate specialist agent.
        </div>
    </div>
    """
    )

suggestions = [
    "Where is order 5002?",
    "What is the current plan for customer 1002?",
    "How long does a refund take?",
]

for i, question in enumerate(suggestions):

    if st.button(
        question,
        key=f"suggestion_{i}",
        use_container_width=True,
    ):
        st.session_state.chat_input = question
        st.rerun()


# =========================================================
# CHAT HISTORY
# =========================================================

for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"],
        avatar="🤖" if msg["role"] == "assistant" else "👤",
    ):
        st.markdown(msg["content"])


# =========================================================
# CHAT INPUT
# =========================================================

if prompt := st.chat_input(
    "Ask about an order, customer, refund, or plan...", key="chat_input"
):

    # ---------------- User message ----------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message(
        "user",
        avatar="👤",
    ):
        st.markdown(prompt)

    # ---------------- Convert to LangChain messages ----------------

    langchain_messages = []

    for msg in st.session_state.messages:

        if msg["role"] == "user":

            langchain_messages.append(HumanMessage(content=msg["content"]))

        else:

            langchain_messages.append(AIMessage(content=msg["content"]))

    # ---------------- Invoke graph ----------------

    with st.spinner("Thinking..."):

        result = graph.invoke(
            {"messages": langchain_messages},
            config=config,
        )

    answer = result["messages"][-1].content

    # ---------------- Save response ----------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

    st.session_state.workflow = result.get("workflow", [])

    # ---------------- Display response ----------------

    with st.chat_message(
        "assistant",
        avatar="🤖",
    ):
        st.markdown(answer)


# =========================================================
# WORKFLOW
# =========================================================

if st.session_state.workflow:

    workflow_html = """
    <div class="workflow-box">
        <div class="workflow-title">
            Agent workflow
        </div>
    """

    for step in st.session_state.workflow:
        workflow_html += f"""
        <div class="workflow-step">
            {step}
        </div>
        """

    workflow_html += "</div>"

    st.html(workflow_html)


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        SupportFlow AI · LangGraph · LangChain · ChromaDB · SQLite
    </div>
    """,
    unsafe_allow_html=True,
)
