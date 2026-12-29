
from agent.llm import generate_text


def generate_report(topic, results):

    if not results:
        raise ValueError("Cannot generate a report without research results.")

    sources = []
    seen_urls = set()

    # Collect a maximum of 12 unique sources.
    for result in results:

        findings = result.get("findings", [])

        for finding in findings:

            title = finding.get("title", "").strip()
            url = finding.get("url", "").strip()
            content = finding.get("content", "").strip()

            if not url or not content:
                continue

            if url in seen_urls:
                continue

            seen_urls.add(url)

            sources.append({
                "number": len(sources) + 1,
                "title": title,
                "url": url,
                "content": content[:700]
            })

            if len(sources) >= 12:
                break

        if len(sources) >= 12:
            break

    if not sources:
        raise ValueError("No usable research sources were collected.")

    # Prepare research material for the LLM.
    research_material = ""

    for source in sources:

        research_material += (
            f"\nSOURCE [{source['number']}]\n"
            f"Title: {source['title']}\n"
            f"URL: {source['url']}\n"
            f"Content: {source['content']}\n"
        )

    system_prompt = """
    You are a professional research analyst.

    Write a clear and informative research report using
    ONLY the supplied research sources.

    Structure:

    1. Title
    2. Introduction
    3. Main findings with appropriate headings
    4. Important limitations or disagreements
    5. Conclusion
    6. References

    Requirements:

    - Aim for approximately 600-800 words.
    - Cite factual claims using source numbers, e.g. [1].
    - Only cite sources that support the relevant claims.
    - Never invent facts, statistics or references.
    - Include the original URLs in the References section.
    - If information is missing, acknowledge the limitation.
    - Keep the writing concise and avoid repetition.
    """

    user_prompt = f"""
    RESEARCH TOPIC:
    {topic}

    RESEARCH SOURCES:
    {research_material}

    Produce the complete research report.
    """

    report = generate_text(system_prompt, user_prompt)

    return report
