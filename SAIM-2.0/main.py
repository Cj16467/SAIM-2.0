from saim.assistant import SAIMAssistant
from saim.config import settings
from saim.voice import Voice

def main():
    print(f"\n{settings.assistant_name} 2.0 — Personal AI Assistant")
    print("Type 'exit' to quit. Type 'voice' to toggle voice input if installed.\n")

    assistant = SAIMAssistant()
    voice = Voice()
    voice_enabled = False

    while True:
        try:
            if voice_enabled:
                user_text = voice.listen()
                if not user_text:
                    continue
                print(f"You: {user_text}")
            else:
                user_text = input("You: ").strip()

            if user_text.lower() in {"exit", "quit", "goodbye"}:
                print(f"{settings.assistant_name}: Catch you later.")
                break
            if user_text.lower() == "voice":
                voice_enabled = not voice_enabled
                print(f"Voice input {'enabled' if voice_enabled else 'disabled'}.")
                continue
            if not user_text:
                continue

            answer = assistant.respond(user_text)
            print(f"\n{settings.assistant_name}: {answer}\n")
            if voice.tts_available:
                voice.speak(answer)
        except KeyboardInterrupt:
            print("\nGoodbye.")
            break
        except Exception as exc:
            print(f"\nS.A.I.M. encountered an error: {exc}\n")

if __name__ == "__main__":
    main()
