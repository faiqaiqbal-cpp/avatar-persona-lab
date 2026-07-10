import streamlit as st

from avatar_engine import AvatarEngine


st.set_page_config(
    page_title="Avatar Persona Lab",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Avatar Persona Lab")
st.write(
    "A small AI avatar demo that returns natural replies with emotion, "
    "facial expression, gesture, and tone cues."
)

if "engine" not in st.session_state:
    st.session_state.engine = AvatarEngine()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Avatar Profile")
    st.write("**Name:** Ava")
    st.write("**Role:** AI avatar assistant")
    st.write("**Focus:** Digital humans, AI avatars, motion capture, and interactive virtual characters")

    st.divider()

    st.header("Demo Features")
    st.write(" Persona-based replies")
    st.write(" Emotion cues")
    st.write(" Facial expression cues")
    st.write(" Gesture cues")
    st.write(" Tone cues")
    st.write(" Basic memory")
    st.write(" Live-data hallucination guard")

    st.divider()

    if st.button("Reset Conversation"):
        st.session_state.engine.reset_history()
        st.session_state.messages = []
        st.success("Conversation reset.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message["role"] == "assistant" and "cues" in message:
            cues = message["cues"]
            st.caption(
                f"Emotion: {cues['emotion']} | "
                f"Expression: {cues['expression']} | "
                f"Gesture: {cues['gesture']} | "
                f"Tone: {cues['tone']}"
            )

user_message = st.chat_input("Talk to Ava...")

if user_message:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message,
        }
    )

    with st.chat_message("user"):
        st.write(user_message)

    try:
        response = st.session_state.engine.chat(user_message)

        assistant_message = {
            "role": "assistant",
            "content": response.reply,
            "cues": {
                "emotion": response.emotion,
                "expression": response.expression,
                "gesture": response.gesture,
                "tone": response.tone,
            },
        }

        st.session_state.messages.append(assistant_message)

        with st.chat_message("assistant"):
            st.write(response.reply)
            st.caption(
                f"Emotion: {response.emotion} | "
                f"Expression: {response.expression} | "
                f"Gesture: {response.gesture} | "
                f"Tone: {response.tone}"
            )

    except Exception as error:
        st.error(f"Error: {error}")