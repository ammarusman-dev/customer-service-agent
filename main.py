from agent import CustomerServiceAgent


def main():
    print("=" * 55)
    print("  TechStore Agentic Customer Service (Make AI)")
    print("  Type 'exit' to quit.")
    print("=" * 55)

    try:
        agent = CustomerServiceAgent()
    except Exception as e:
        print(f"\n[Startup Error]: {e}")
        return

    while True:
        try:
            user_input = input("\nCustomer: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ("exit", "quit"):
                print("\nAgent: Thank you for contacting TechStore. Goodbye!")
                break

            reply = agent.send_message(user_input)
            print(f"\nAgent: {reply}")
        except KeyboardInterrupt:
            print("\n\nAgent: Session ended. Goodbye!")
            break
        except Exception as e:
            print(f"\n[Error]: {e}")


if __name__ == "__main__":
    main()
