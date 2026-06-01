import json
import re
from typing import Any, Dict


def parse_json_response(response: str) -> Dict[str, Any]:
    """Parse an LLM response into a JSON object, tolerating minimal formatting wrappers."""
    if response is None:
        raise ValueError("LLM response is empty.")

    cleaned = response.strip()
    if not cleaned:
        raise ValueError("LLM response is empty after stripping whitespace.")

    # Remove markdown code fences if present.
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned, flags=re.IGNORECASE)

    # Extract JSON object if the response contains prefixed text.
    if not cleaned.startswith("{"):
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start : end + 1]

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as error:
        raise ValueError(f"LLM response is not valid JSON: {error}\n{response}")
