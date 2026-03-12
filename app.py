from flask import Flask, render_template, jsonify
from parser import parse_line
from analyzer import LogAnalyzer

app = Flask(__name__)


def analyze_logs():

    analyzer = LogAnalyzer()
    logs = []

    with open("logs/server.log") as file:

        for line in file:

            log = parse_line(line)

            if log:
                analyzer.process(log)
                logs.append(log)

    summary = analyzer.summary()

    return {
        "levels": summary["levels"],
        "errors": summary["top_errors"],
        "logs": logs[-50:]
    }


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/logs")
def api_logs():
    return jsonify(analyze_logs())


if __name__ == "__main__":
    app.run(debug=True)