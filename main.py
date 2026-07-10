from avatar_engine import AvatarEngine


def print_avatar_response(response):
    print("\nAva:")
    print(response.reply)

    print("\nAvatar Cues:")
    print(f"Emotion: {response.emotion}")
    print(f"Expression: {response.expression}")
    print(f"Gesture: {response.gesture}")
    print(f"Tone: {response.tone}")
    print("-" * 50)


def main():
    print("Avatar Persona Lab started.")
    print('Talk to Ava. Type "exit" to stop.')
    print('Type "reset" to clear conversation memory.')
    print("-" * 50)

    try:
        engine = AvatarEngine()
    except Exception as error:
        print(f"Setup error: {error}")
        return

    while True:
        user_message = input("\nYou: ").strip()

        if user_message.lower() in ["exit", "quit"]:
            print("Goodbye.")
            break

        if user_message.lower() == "reset":
            engine.reset_history()
            print("Conversation memory cleared.")
            continue

        try:
            response = engine.chat(user_message)
            print_avatar_response(response)

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()