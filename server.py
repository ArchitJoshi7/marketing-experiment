import os
import sys
from typing import Any, Dict

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

# Ensure current directory is on path for local imports
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from agents.planner_agent import run_planner
from agents.designer_agent import run_designer
from agents.reviewer_agent import run_reviewer
from agents.advisor_agent import run_advisor
from services.llm_service import NvidiaMistralClient

app = Flask(__name__, static_folder="web", static_url_path="")
CORS(app)


@app.route("/", methods=["GET"])
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/experiment", methods=["POST"])
def api_experiment():
    payload: Dict[str, Any] = request.get_json() or {}
    product = payload.get("product", "")
    audience = payload.get("audience", "")
    goal = payload.get("goal", "")
    channel = payload.get("channel", "")

    try:
        llm_client = NvidiaMistralClient()
        planner = run_planner(product, audience, goal, channel, llm_client=llm_client)
        designer = run_designer(planner, llm_client=llm_client)
        reviewer = run_reviewer(planner, designer, llm_client=llm_client)
        advisor = run_advisor(planner, designer, reviewer, llm_client=llm_client)

        return jsonify({"planner": planner, "designer": designer, "reviewer": reviewer, "advisor": advisor})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"Starting server on http://localhost:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)
