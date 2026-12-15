


import streamlit as st
import textwrap

from src.chatbot import CollegeHelpdeskChatbot

st.set_page_config(
    page_title="College Helpdesk Portal",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

.stApp {
    background-color: #f7f9fc;
}

.block-container {
    max-width: 950px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.main-title {
    font-size: 34px;
    font-weight: 700;
    color: #17365d;
    text-align: center;
    margin-bottom: 5px;
}

.main-subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
    margin-bottom: 25px;
}

.welcome-card {
    background-color: #eaf2ff;
    padding: 22px;
    border-radius: 12px;
    border-left: 5px solid #2563eb;
    margin-bottom: 25px;
}

.welcome-title {
    font-size: 22px;
    font-weight: 700;
    color: #17365d;
}

.welcome-text {
    color: #475569;
    font-size: 16px;
    margin-top: 10px;
    line-height: 1.7;
}

section[data-testid="stSidebar"] {
    background-color: #f0f4fa;
}

.stChatInput {
    border-radius: 12px;
}

.stButton button {
    border-radius: 8px;
}

.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    padding-top: 30px;
}

</style>
""", unsafe_allow_html=True)

SIMILARITY_THRESHOLD = 0.30

@st.cache_resource
def load_chatbot():

    """
    Load chatbot with a fixed similarity threshold.
    Students cannot change this setting.
    """

    return CollegeHelpdeskChatbot(
        threshold=SIMILARITY_THRESHOLD
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:

    st.title("🎓 College Helpdesk")

    st.caption("Student Support Portal")

    st.divider()

    st.subheader("How can we help you?")

    st.write(
        "Our Intelligent College Helpdesk Assistant "
        "helps students find information about "
        "college-related services."
    )

    st.divider()

    st.subheader("Available Services")

    st.markdown("""
    - 🎓 Admissions
    - 📚 Academics
    - 💼 Placements
    - 💰 Scholarships
    - 📝 Examinations
    - 🏫 Campus Facilities
    """)

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()

    st.caption("College Helpdesk Assistant")

try:

    chatbot = load_chatbot()

except Exception as error:

    st.error(
        f"Unable to initialize the chatbot: {error}"
    )

    st.stop()

st.markdown(
    '<div class="main-title">'
    '🎓 Intelligent College Helpdesk'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">'
    'Your digital assistant for college information '
    'and student support'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

if not st.session_state.messages:

    with st.container(border=True):

        st.subheader("🎓 Welcome to the College Helpdesk!")

        st.write("Hello, Student! 👋")

        st.write(
            "Have a question about your college? "
            "I am here to help you."
        )

        st.info(
            "Ask me about admissions, academics, placements, "
            "scholarships, examinations and campus facilities."
        )

    st.subheader("What can I help you with today?")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 🎓 Admissions")
            st.write("How can I apply for admission?")

        with st.container(border=True):
            st.markdown("### 📚 Academics")
            st.write("Where can I find academic information?")

        with st.container(border=True):
            st.markdown("### 💼 Placements")
            st.write("What placement opportunities are available?")

    with col2:
        with st.container(border=True):
            st.markdown("### 💰 Scholarships")
            st.write("How can I apply for a scholarship?")

        with st.container(border=True):
            st.markdown("### 📝 Examinations")
            st.write("Where can I find examination details?")

        with st.container(border=True):
            st.markdown("### 🏫 Campus Facilities")
            st.write("What facilities are available on campus?")

    st.divider()

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            response = message.get("response")

            if response:

                if response["status"] == "success":

                    st.caption(
                        f"📂 Category: {response['category']}"
                    )

                    st.caption(
                        "🎯 Matching Score: "
                        f"{response['similarity_score']:.2%}"
                    )

                    st.markdown(
                        f"**Matched question:** "
                        f"{response['matched_question']}"
                    )

                    if response.get("suggestions"):

                        with st.expander(
                            "View related questions"
                        ):

                            for index, suggestion in enumerate(
                                response["suggestions"],
                                start=1
                            ):

                                st.write(
                                    f"**{index}.** "
                                    f"{suggestion['question']}"
                                )

                                st.caption(
                                    f"Category: {suggestion['category']} "
                                    f"| Score: "
                                    f"{suggestion['similarity_score']:.2%}"
                                )

                elif response["status"] == "not_found":

                    st.caption(
                        "No reliable answer was found for this question. "
                        f"Best matching score: "
                        f"{response['similarity_score']:.2%}"
                    )

user_question = st.chat_input(
    "Type your college-related question here..."
)

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    response = chatbot.get_response(user_question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response["answer"],
        "response": response
    })

    st.rerun()

st.markdown("""
<div class="footer">
    Intelligent College Helpdesk Assistant
    <br>
    Providing quick and accessible college information
</div>
""", unsafe_allow_html=True)
