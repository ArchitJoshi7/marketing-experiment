from typing import Dict, Any

from services.llm_service import NvidiaMistralClient
from utils.json_utils import parse_json_response
from utils.prompts import get_designer_prompt


def run_designer(
    planner_output: Dict[str, Any],
    llm_client: NvidiaMistralClient | None = None,
) -> Dict[str, Any]:
    """Run the test design analytical agent."""
    client = llm_client or NvidiaMistralClient()
    prompt = get_designer_prompt(planner_output)
    response = client.generate(prompt)
    output = parse_json_response(response)
    return {
        "control_version": output.get("control_version", ""),
        "variant_version": output.get("variant_version", ""),
        "success_metric": output.get("success_metric", ""),
        "secondary_metrics": output.get("secondary_metrics", []),
    }
