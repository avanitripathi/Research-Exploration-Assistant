import os
from serpapi import GoogleSearch


def serpapi_search(query):
    """Run a live Google search using SerpAPI and return top organic results."""

    api_key = os.getenv("SERPAPI_API_KEY")

    if not api_key:
        return "SERPAPI_API_KEY is not set."

    params = {
        "engine": "google",
        "q": query,
        "api_key": api_key,
        "hl": "en",
        "gl": "us",
        "num": 5,
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    organic_results = results.get("organic_results", [])

    if not organic_results:
        return f"No live search results found for: {query}"

    formatted = []

    for item in organic_results[:5]:
        title = item.get("title", "No title")
        link = item.get("link", "No link")
        snippet = item.get("snippet", "No snippet")

        formatted.append(
            f"Title: {title}\n"
            f"Link: {link}\n"
            f"Snippet: {snippet}"
        )

    return "\n\n".join(formatted)