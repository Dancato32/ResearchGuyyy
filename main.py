
from agent.brain import start_research


def main():

    print("=" * 50)
    print("       WELCOME TO RESEARCHMATE AI")
    print("=" * 50)

    topic = input("\nEnter your research topic: ").strip()

    if not topic:
        print("Please enter a research topic.")
        return

    try:

        state = start_research(topic)

        print("\n" + "=" * 50)
        print("          RESEARCH COMPLETED")
        print("=" * 50)

        print(f"\nTopic: {state.topic}")
        print(f"Searches completed: {state.searches_completed}")
        print(f"Status: {state.status}")

        if state.errors:
            print(f"Search errors: {len(state.errors)}")

        print("\n" + "=" * 50)
        print("              FINAL REPORT")
        print("=" * 50)

        print(state.report)

    except Exception as error:

        print("\nResearchMate encountered an error.")
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
