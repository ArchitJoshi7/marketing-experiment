from typing import Dict, Any

from services.llm_service import NvidiaMistralClient
from utils.json_utils import parse_json_response
from utils.prompts import get_planner_prompt


def run_planner(
    product: str,
    audience: str,
    goal: str,
    channel: str,
    llm_client: NvidiaMistralClient | None = None,
) -> Dict[str, Any]:
    """Run the experiment planner analytical agent."""
    client = llm_client or NvidiaMistralClient()
    prompt = get_planner_prompt(product, audience, goal, channel)
    response = client.generate(prompt)
    output = parse_json_response(response)
    return {
        "objective": output.get("objective", ""),
        "hypothesis": output.get("hypothesis", ""),
        "primary_variable": output.get("primary_variable", ""),
        "reasoning": output.get("reasoning", ""),
    }
