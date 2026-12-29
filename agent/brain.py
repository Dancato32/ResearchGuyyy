
from agent.llm import generate_text
from agent.state import ResearchState
from agent.tools import search_tool
from research.report import generate_report

import json


def generate_research_questions(topic):

    system_prompt = """
    You are an expert research planner.

    Break the research topic into useful, specific questions.

    Return ONLY valid JSON in this format:

    {
        "questions": [
            "First research question",
            "Second research question",
            "Third research question"
        ]
    }

    Generate between 3 and 5 relevant questions.
    """

    user_prompt = f"Create research questions for this topic: {topic}"

    response = generate_text(system_prompt, user_prompt)

    try:
        data = json.loads(response)

        questions = data.get("questions", [])

        if not isinstance(questions, list):
            raise ValueError("The questions field must be a list.")

        questions = [
            question.strip()
            for question in questions
            if isinstance(question, str) and question.strip()
        ]

        if not 3 <= len(questions) <= 5:
            raise ValueError(
                "The AI must generate between 3 and 5 questions."
            )

        return questions

    except json.JSONDecodeError as error:
        raise ValueError(
            f"The AI did not return valid JSON: {response}"
        ) from error


def start_research(topic):

    topic = topic.strip()

    if not topic:
        raise ValueError("Please provide a research topic.")

    state = ResearchState(topic=topic)

    try:

        
        state.status = "planning"

        print(f"\nStarting research on: {topic}")

        state.questions = generate_research_questions(topic)

        print("\nResearch questions:")

        for question in state.questions:
            print(f"- {question}")

        
        state.status = "researching"

        for question in state.questions:

            print(f"\nResearching: {question}")

            try:
                result = search_tool(question)

                state.results.append(result)
                state.searches_completed += 1

            except Exception as error:
                state.errors.append({
                    "question": question,
                    "error": str(error)
                })

                print(f"Search failed: {error}")

        if not state.results:
            raise RuntimeError(
                "ResearchMate could not collect any research results."
            )

       
        state.status = "generating_report"

        print("\nGenerating your research report...")

        state.report = generate_report(
            state.topic,
            state.results
        )

        
        state.status = "completed"

        return state

    except Exception:
        state.status = "failed"
        raise
