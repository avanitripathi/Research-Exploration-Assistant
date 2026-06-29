# research agent logic
import json
import os
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI

from search_data import SEARCH_RESULTS
from serp_search import serpapi_search

load_dotenv()

client = OpenAI(
    api_key=os.getenv("BLUESMIND_API_KEY"),
    base_url=os.getenv("BLUESMIND_BASE_URL")
)


def web_search(query):
    """Use SerpAPI for live search, or fall back to stubbed search results."""
    use_serpapi = os.getenv("USE_SERPAPI", "false").lower() == "true"

    if use_serpapi:
        return serpapi_search(query)

    return SEARCH_RESULTS.get(
        query.lower(),
        f"No exact stubbed results found for: {query}"
    )


def run_agent(goal, tools, max_steps=6):
    """Run the research agent using think-act-observe steps."""
    trace = []
    findings = []

    planned_queries = [
        goal,
        f"benefits of {goal}",
        f"risks of {goal}"
    ]

    for step in range(1, max_steps + 1):
        if step > len(planned_queries):
            thought = "I have enough findings to write the final report."

            trace.append({
                "step": step,
                "thought": thought,
                "action": "final",
                "observation": "Research complete."
            })
            break

        query = planned_queries[step - 1]
        thought = f"I need to research: {query}"

        if "search" not in tools:
            raise ValueError("Missing required search tool.")

        result = tools["search"](query)

        findings.append({
            "query": query,
            "result": result
        })

        trace.append({
            "step": step,
            "thought": thought,
            "action": "search",
            "query": query,
            "observation": result
        })

    report = make_report(goal, findings)
    save_trace(goal, report, trace)

    return report, trace


def make_report(goal, findings):
    findings_text = json.dumps(findings, indent=2)

    prompt = f"""
You are a research planning assistant.

The user is exploring this research topic:
{goal}

Live search findings:
{findings_text}

Your task:
Generate exactly 5 bullet points identifying key areas a researcher should explore further when writing a research paper on this topic.

Each bullet point should:
- Name a clear research area.
- Explain why that area matters.
- Mention what kind of evidence, data, or sources the researcher should look for.
- Be specific to the topic.
- Be useful for planning a research paper, not a final report.

Rules:
- Do not write a full research report.
- Do not invent fake citations.
- Use the live search findings as context.
- If search findings are weak, say what evidence is missing.
- Format as exactly 5 bullets.
"""

    response = client.chat.completions.create(
        model=os.getenv("BLUESMIND_MODEL"),
        temperature=0.3,
        messages=[
            {
                "role": "system",
                "content": "You help researchers identify focused areas for deeper academic exploration."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    print("USED BLUESMIND LLM")

    return response.choices[0].message.content


def save_trace(goal, report, trace):
    """Save the report and full run trace to a JSON file."""
    os.makedirs("outputs", exist_ok=True)

    output = {
        "created_at": datetime.now().isoformat(),
        "goal": goal,
        "report": report,
        "trace": trace
    }

    with open("outputs/report_trace.json", "w") as file:
        json.dump(output, file, indent=2)


if __name__ == "__main__":
    tools = {
        "search": web_search
    }

    goal = input("Enter a research topic: ")
    report, trace = run_agent(goal, tools, max_steps=6)

    print(report)
    print("Saved trace to outputs/report_trace.json")