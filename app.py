"""ChatGPT-style FAQ chat interface."""
import streamlit as st

from chatbot import FAQBot


st.set_page_config(
    page_title="ShopGPT",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    :root {
        --sidebar: #171717;
        --surface: #202020;
        --border: #343434;
        --muted: #a3a3a3;
        --text: #ececec;
    }

    .stApp {
        background: #212121;
        color: var(--text);
    }

    [data-testid="stSidebar"] {
        background: var(--sidebar);
        border-right: 1px solid #282828;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1rem;
    }

    [data-testid="stHeader"] {
        background: transparent;
        height: 0;
    }

    [data-testid="stToolbar"] {
        visibility: hidden;
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    .main .block-container {
        max-width: 820px;
        padding-top: 1.25rem;
        padding-bottom: 7.5rem;
    }

    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 9px 0 15px;
        margin-bottom: 12px;
        border-bottom: 1px solid #303030;
    }

    .topbar-brand {
        display: flex;
        align-items: center;
        gap: 9px;
        color: #f1f1f1;
        font-size: 15px;
        font-weight: 650;
    }

    .topbar-icon {
        width: 29px;
        height: 29px;
        display: grid;
        place-items: center;
        border-radius: 9px;
        background: #10a37f;
        font-size: 15px;
    }

    .topbar-status {
        color: #a6a6a6;
        font-size: 12px;
        border: 1px solid #3a3a3a;
        border-radius: 20px;
        padding: 5px 10px;
    }

    [data-testid="stChatMessage"] {
        background: transparent;
        border: none;
        padding: 1rem 0;
    }

    [data-testid="stChatMessageAvatarAssistant"] {
        background: #10a37f;
        color: white;
    }

    [data-testid="stChatMessageAvatarUser"] {
        background: #6264a7;
        color: white;
    }

    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li {
        color: var(--text);
        font-size: 15.5px;
        line-height: 1.65;
    }

    [data-testid="stChatInput"] {
        max-width: 820px;
        margin: 0 auto;
        padding-bottom: 1.1rem;
    }

    [data-testid="stChatInput"] > div {
        background: #2f2f2f;
        border: 1px solid #454545;
        border-radius: 24px;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.18);
    }

    [data-testid="stChatInput"] textarea {
        color: var(--text);
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #ababab;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 10px;
        color: white;
        font-size: 18px;
        font-weight: 700;
        padding: 0 8px 18px 8px;
        border-bottom: 1px solid #303030;
        margin-bottom: 14px;
    }

    .brand-mark {
        width: 28px;
        height: 28px;
        border-radius: 8px;
        display: grid;
        place-items: center;
        background: #10a37f;
        font-size: 15px;
    }

    .new-chat {
        display: flex;
        align-items: center;
        justify-content: space-between;
        width: 100%;
        color: #ececec;
        background: #242424;
        border: 1px solid #343434;
        border-radius: 12px;
        padding: 11px 12px;
        margin-bottom: 18px;
        font-size: 14px;
    }

    .sidebar-label {
        color: #8f8f8f;
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin: 10px 8px 8px;
    }

    .welcome {
        min-height: min(42vh, 360px);
        display: flex;
        flex-direction: column;
        justify-content: center;
        text-align: center;
        padding: 10px 18px 24px;
    }

    .welcome-icon {
        width: 58px;
        height: 58px;
        border-radius: 18px;
        background: #10a37f;
        display: grid;
        place-items: center;
        margin: 0 auto 18px;
        color: white;
        font-size: 25px;
        font-weight: 800;
        box-shadow: 0 12px 35px rgba(16, 163, 127, 0.15);
    }

    .welcome h1 {
        color: #f1f1f1;
        font-size: clamp(28px, 4vw, 38px);
        font-weight: 650;
        margin: 0 0 8px;
    }

    .welcome p {
        color: #9a9a9a;
        margin: 0 0 12px;
        font-size: 15px;
    }

    .welcome-hint {
        color: #858585;
        font-size: 12px;
        margin: -3px 0 12px;
    }

    .st-key-prompt-grid [data-testid="stButton"] button {
        min-height: 76px;
        width: 100%;
        padding: 14px 16px;
        white-space: normal;
        background: #272727;
        border: 1px solid #3a3a3a;
        border-radius: 14px;
        color: #e7e7e7;
        transition: background 120ms ease, border-color 120ms ease, transform 120ms ease;
    }

    .st-key-prompt-grid [data-testid="stButton"] button:hover {
        background: #303030;
        border: 1px solid #555;
        transform: translateY(-1px);
    }

    .st-key-prompt-grid [data-testid="stButton"] button p {
        line-height: 1.5;
        text-align: left;
    }

    .st-key-faq-browser [data-testid="stButton"] button {
        width: 100%;
        padding: 7px 9px;
        border-radius: 8px;
        white-space: normal;
        color: #d4d4d4;
    }

    .st-key-faq-browser [data-testid="stButton"] button:hover {
        background: #262626;
        color: white;
    }

    [data-testid="stButton"] button {
        background: transparent;
        border: none;
        color: #d7d7d7;
        text-align: left;
        padding: 0;
    }

    [data-testid="stButton"] button:hover {
        border: none;
        color: white;
        background: transparent;
    }

    .sidebar-new [data-testid="stButton"] button {
        width: 100%;
        background: #242424;
        border: 1px solid #343434;
        border-radius: 12px;
        padding: 10px 12px;
        color: #ececec;
    }

    .sidebar-new [data-testid="stButton"] button:hover {
        background: #2c2c2c;
        border-color: #414141;
    }

    .delete-history [data-testid="stButton"] button {
        width: 100%;
        border: 1px solid #4a3434;
        border-radius: 10px;
        padding: 9px 12px;
        color: #ffaaa3;
        margin-top: 8px;
    }

    .delete-history [data-testid="stButton"] button:hover {
        background: #3a2222;
        border-color: #7a4646;
        color: #ffc0ba;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


bot = st.cache_resource(FAQBot)()
history = st.session_state.setdefault("history", [])
confirm_delete = st.session_state.setdefault("confirm_delete", False)


def add_question(question):
    answer, matched, _ = bot.reply(question)
    note = f"Related FAQ: {matched}" if matched else ""
    history.extend([("user", question, ""), ("assistant", answer, note)])


with st.sidebar:
    st.markdown(
        '<div class="brand"><div class="brand-mark">S</div><span>ShopGPT</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="sidebar-new">', unsafe_allow_html=True)
    if st.button("＋  New chat", use_container_width=True):
        history.clear()
        st.session_state.confirm_delete = False
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    if history:
        st.markdown('<div class="delete-history">', unsafe_allow_html=True)
        if st.button("🗑  Delete history", use_container_width=True):
            st.session_state.confirm_delete = True
        st.markdown("</div>", unsafe_allow_html=True)

        if confirm_delete:
            st.warning("Delete all messages?")
            confirm_col1, confirm_col2 = st.columns(2)
            with confirm_col1:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.confirm_delete = False
                    st.rerun()
            with confirm_col2:
                if st.button("Delete", use_container_width=True):
                    history.clear()
                    st.session_state.confirm_delete = False
                    st.rerun()

    with st.container(key="faq-browser"):
        with st.expander(f"Browse FAQs · {len(bot.faqs)}"):
            search = st.text_input(
                "Search FAQs",
                placeholder="Search all questions...",
                label_visibility="collapsed",
            )
            matches = [
                (index, faq)
                for index, faq in enumerate(bot.faqs)
                if search.casefold() in faq["question"].casefold()
            ]
            if not matches:
                st.caption("No matching questions. Try another search.")
            else:
                st.caption(f"{len(matches)} questions found")
                for index, faq in matches:
                    if st.button(
                        faq["question"],
                        key=f"faq-{index}",
                        use_container_width=True,
                    ):
                        add_question(faq["question"])
                        st.rerun()

st.markdown(
    """
    <div class="topbar">
        <div class="topbar-brand"><span class="topbar-icon">S</span>ShopGPT</div>
        <span class="topbar-status">Store help desk</span>
    </div>
    """,
    unsafe_allow_html=True,
)


if not history:
    st.markdown(
        """
        <div class="welcome">
            <div class="welcome-icon">S</div>
            <h1>How can I help?</h1>
            <p>Ask me about orders, returns, payments, or delivery.</p>
            <div class="welcome-hint">Choose a suggestion or type your question below.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key="prompt-grid"):
        col1, col2 = st.columns(2)
        prompts = [
            ("📦  Track an order", "Where is my package?"),
            ("↩️  Returns", "What is your return policy?"),
            ("💳  Payments", "What payment methods do you accept?"),
            ("🚚  Delivery", "How long does delivery take?"),
        ]
        for col, (title, question) in zip([col1, col1, col2, col2], prompts):
            with col:
                if st.button(
                    f"**{title}**  \n{question}",
                    key=f"prompt-{question}",
                    use_container_width=True,
                ):
                    add_question(question)
                    st.rerun()

else:
    for role, text, note in history:
        avatar = "🛍️" if role == "assistant" else "👤"
        with st.chat_message(role, avatar=avatar):
            st.write(text)
            if note:
                st.caption(note)


question = st.chat_input("Message ShopGPT")
if question:
    add_question(question)
    st.rerun()
