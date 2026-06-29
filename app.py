#web application controller
from flask import Flask, render_template, request
from lab3_research import run_agent, web_search


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    """Show the homepage and process submitted research topics."""
    report = None
    trace = None
    topic = ""

    if request.method == "POST":
        topic = request.form.get("topic", "").strip()

        if topic:
            tools = {
                "search": web_search
            }

            report, trace = run_agent(topic, tools, max_steps=6)

    return render_template(
        "index.html",
        report=report,
        trace=trace,
        topic=topic
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)