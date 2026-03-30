from app.chat import ChatSession

def print_help() -> None:
    print("\nCommands:")
    print("/help                Show commands")
    print("/clear               Clear conversation history")
    print("/persona mentor      Switch to mentor persona")
    print("/persona architect   Switch to architect persona")
    print("/persona reviewer    Switch to reviewer persona")
    print("/exit                Quit\n")

def main() -> None:
    session = ChatSession()

    print("AI Engineering Assistant")
    print("Type /help for commands.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input == "/exit":
            print("Goodbye.")
            break

        if user_input == "/help":
            print_help()
            continue

        if user_input == "/clear":
            session.clear()
            print("Conversation history cleared.\n")
            continue

        if user_input.startswith("/persona "):
            persona = user_input.replace("/persona ", "").strip()
            try:
                session.set_persona(persona)
                print(f"Switched persona to: {persona}\n")
            except ValueError as exc:
                print(f"{exc}\n")
            continue

        try:
            answer = session.ask(user_input)
            print(f"AI: {answer}\n")
        except Exception as exc:
            print(f"Error: {exc}\n")

if __name__ == "__main__":
    main()