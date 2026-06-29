# JURS Research Exploration Assistant

An AI-powered research planning assistant built for a university research workflow.

This project demonstrates an autonomous research agent that performs iterative web searches, reasons through findings, and generates focused research directions for students beginning academic research.

The interface design was inspired by the University of Texas at Dallas's (UTD) Jindal Undergraduate Research Program (JURS) to create a familiar experience for undergraduate researchers. The project is an independent prototype and is not affiliated with UTD.

---

## Features

- AI-powered research planning
- Think → Act → Observe agent workflow
- Live Google search using SerpAPI
- BluesMind LLM integration
- Research trace logging
- Interactive Flask web application

---

## Technologies

- Python
- Flask
- OpenAI-compatible API (BluesMind)
- SerpAPI
- HTML
- CSS
- JSON

---

## Architecture

1. User enters a research topic.
2. The agent plans search queries.
3. SerpAPI retrieves live search results.
4. BluesMind analyzes findings.
5. The agent generates five research areas.
6. A reasoning trace is saved for inspection.

---

## Screenshots

### Home Page

![Home](images/homepage.png)

### Research Prompt

![Research Prompt](images/report-prompt.png)

### Generated Research Areas

![Generated Ideas](images/generated-ideas.png)

### Agent Run Trace

![Agent Trace](images/agent-run-trace.png)

---

## Future Improvements

- Multi-agent collaboration
- Citation generation
- PDF export
- Conversation history
- Research source ranking