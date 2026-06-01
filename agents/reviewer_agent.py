from typing import Dict, Any

from services.llm_service import NvidiaMistralClient
from utils.json_utils import parse_json_response
from utils.prompts import get_reviewer_prompt


def run_reviewer(
    planner_output: Dict[str, Any],
    designer_output: Dict[str, Any],
    llm_client: NvidiaMistralClient | None = None,
) -> Dict[str, Any]:
    """Run the risk reviewer analytical agent."""
    client = llm_client or NvidiaMistralClient()
    prompt = get_reviewer_prompt(planner_output, designer_output)
    response = client.generate(prompt)
    output = parse_json_response(response)
    return {
        "risks": output.get("risks", []),
        "biases": output.get("biases", []),
        "recommendations": output.get("recommendations", []),
    }
