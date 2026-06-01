from typing import Dict, Any

from services.llm_service import NvidiaMistralClient
from utils.json_utils import parse_json_response
from utils.prompts import get_advisor_prompt


def run_advisor(
    planner_output: Dict[str, Any],
    designer_output: Dict[str, Any],
    reviewer_output: Dict[str, Any],
    llm_client: NvidiaMistralClient | None = None,
) -> Dict[str, Any]:
    """Run the marketing advisor analytical agent."""
    client = llm_client or NvidiaMistralClient()
    prompt = get_advisor_prompt(planner_output, designer_output, reviewer_output)
    response = client.generate(prompt)
    output = parse_json_response(response)
    return {
        "priority": output.get("priority", ""),
        "expected_impact": output.get("expected_impact", ""),
        "suggested_duration": output.get("suggested_duration", ""),
        "sample_size_guidance": output.get("sample_size_guidance", ""),
        "final_recommendation": output.get("final_recommendation", ""),
    }
