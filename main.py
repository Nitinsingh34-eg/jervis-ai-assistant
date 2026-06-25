"""
Main entry point for Jervis AI Voice Assistant (CLI Test Mode).
"""

import sys

try:
    from core.brain import Brain, BrainError
except ValueError as error:
    if error.__class__.__name__ == "ConfigurationError":
        print(f"Startup Configuration Error: {error}", file=sys.stderr)
        sys.exit(1)
    raise
except Exception as error:
    print(f"Unexpected error during startup imports: {error}", file=sys.stderr)
    sys.exit(1)



def main() -> None:
    """Runs a simple interactive session with the Jervis Brain."""
    print("Welcome to Jervis AI Voice Assistant (CLI Test Mode)")
    print("Type 'exit' or 'quit' to exit.\n")

    try:
        brain = Brain()
    except Exception as error:
        print(f"Error initializing Brain: {error}", file=sys.stderr)
        sys.exit(1)

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit"):
                print("Jervis: Goodbye!")
                break

            response = brain.generate_response(user_input)
            print(f"Jervis: {response}\n")

        except BrainError as error:
            print(f"Jervis Error: {error}\n", file=sys.stderr)
        except (KeyboardInterrupt, EOFError):
            print("\nJervis: Goodbye!")
            break
        except Exception as error:
            print(f"An unexpected runtime error occurred: {error}\n", file=sys.stderr)


if __name__ == "__main__":
    main()
