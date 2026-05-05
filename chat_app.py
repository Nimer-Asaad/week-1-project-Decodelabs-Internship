import streamlit as st
import random
import datetime

st.set_page_config(page_title="Tiger Assistant", page_icon="🐯")

st.title("🐯 Tiger Assistant")
st.write("A simple rule-based AI chatbot built with Python and Streamlit.")
st.info("This chatbot does not use any external API or LLM. It responds using predefined rules.")

responses = {
    "hi": ["Hello! I am Tiger Assistant.", "Hi there!", "Hey 👋"],
    "hello": ["Hello! Nice to meet you.", "Hi! How can I help you?"],
    "how": ["I'm doing great! Thanks for asking."],
    "name": ["My name is Tiger Assistant 🐯"],
    "streamlit": ["Streamlit is used to build interactive web apps with Python."],
    "python": ["Python is a powerful programming language used in AI and software development."],
    "ai": ["AI means Artificial Intelligence. It allows machines to simulate intelligent behavior."],
    "api": ["This app does not use any external API."],
    "llm": ["This app does not use any external LLM like ChatGPT."],
    "help": ["You can ask me about Python, AI, Streamlit, API, LLM, or type exit to end the chat."],
    "project": ["This project is a rule-based chatbot using dictionary logic and Streamlit UI."],
    "bye": ["Goodbye! Have a great day 👋"],
    "exit": ["Chat ended. Goodbye 👋"],
    "quit": ["Chat ended. See you later 👋"]
}

exit_words = ["exit", "quit", "bye"]

def get_time():
    return datetime.datetime.now().strftime("%H:%M")

def reply(user_message):
    clean_message = user_message.lower().strip()
    words = clean_message.split()

    for word in words:
        if word in responses:
            return random.choice(responses[word])

    return "Sorry, I don't understand that yet. Try typing 'help'."

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm Tiger Assistant 🐯\n\nHow can I help you today?",
            "time": get_time()
        }
    ]

if "chat_ended" not in st.session_state:
    st.session_state.chat_ended = False

if st.button("Clear chat"):
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm Tiger Assistant 🐯\n\nHow can I help you today?",
            "time": get_time()
        }
    ]
    st.session_state.chat_ended = False
    st.rerun()

for message in st.session_state.messages:
    avatar = "😎" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.write(message["content"])
        st.caption(message["time"])

if not st.session_state.chat_ended:
    user_input = st.chat_input("Type your message...")
else:
    user_input = None
    st.warning("Chat has ended. Click Clear chat to start again.")

if user_input:
    current_time = get_time()

    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "time": current_time
    })

    with st.chat_message("user", avatar="😎"):
        st.write(user_input)
        st.caption(current_time)

    bot_reply = reply(user_input)
    bot_time = get_time()

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply,
        "time": bot_time
    })

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Typing..."):
            st.write(bot_reply)
            st.caption(bot_time)

    clean_input = user_input.lower().strip()

    if clean_input in exit_words:
        st.session_state.chat_ended = True
        st.rerun()