import streamlit as st
#import stramlit as st

st.set_page_config(page_title="Fun Chatbot", page_icon=":tada:", layout="wide")
st.title("Fun Chatbot")
st.write("Welcome to the Fun Chatbot! Ask me anything or just have a fun chat.")
if "messages" not in st.session_state:
    st.session_state.messages = []
user_input = st.text_input("You: ", "")

def get_bot_response(user_input):
    if "how are you" in user_input.lower():
        return "I'm just a bunch of code, but thanks for asking!"
    elif "tell me a joke" in user_input.lower():
        return "Why did the scarecrow win an award? Because he was outstanding in his field!"
    elif "what's your name" in user_input.lower():
        return "I'm FunBot, your friendly chatbot!"
    else:
        responses = [
            "That's interesting! Tell me more.",
            "I see. What else?",
            "Can you elaborate on that?",
            "That's a fun topic! Let's discuss it."
        ]
        return random.choice(responses)

if user_input:
    st.session_state.messages.append(("You", user_input))
    bot_response = get_bot_response(user_input)
    st.session_state.messages.append(("FunBot", bot_response))

for sender, message in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**FunBot:** {message}")