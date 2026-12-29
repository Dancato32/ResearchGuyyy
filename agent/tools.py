from research.search import search_web


def search_tool(question):

    results = search_web(question)

    return {
        "question": question,
        "findings": results,
        "source_count": len(results)
    }